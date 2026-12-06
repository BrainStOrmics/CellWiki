import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { describe, expect, it } from "vitest";

import { DaemonRequestError } from "../src/api/client";
import type { AgentEvent, BackgroundJob } from "../src/api/types";
import { TuiController, type ControllerOptions } from "../src/controller";
import { buildLiveLines } from "../src/render/viewport";
import { FakeClient } from "./fake-client";

const noSleep = async (): Promise<void> => undefined;

function controllerFor(
  client: FakeClient,
  options: ControllerOptions = {},
): TuiController {
  const workspace = mkdtempSync(join(tmpdir(), "cellwiki-jobs-"));
  return new TuiController(workspace, {
    clientFactory: async () => client,
    sleep: noSleep,
    ...options,
  });
}

async function connected(
  client: FakeClient,
  options: ControllerOptions = {},
): Promise<TuiController> {
  const controller = controllerFor(client, options);
  await controller.connect();
  return controller;
}

function transcript(controller: TuiController): string {
  return controller.state.transcript.map((line) => line.text).join("\n");
}

function makeJob(overrides: Partial<BackgroundJob> = {}): BackgroundJob {
  return {
    job_id: "job_100",
    kind: "pdf2md",
    status: "running",
    source_id: "paper_alpha",
    thread_id: "thread_1",
    run_id: "run_1",
    stage: "panels",
    progress: {
      stage: "panels",
      stage_index: 3,
      stage_total: 8,
      panels_done: 4,
      panels_total: 10,
      failed_panels: [],
      message: "extracting figure panels",
      percent: 45,
    },
    manifest_path: "raw/paper_alpha/manifest.json",
    error_message: null,
    resume: false,
    ...overrides,
  };
}

describe("/jobs command family", () => {
  it("lists background jobs with stage, panels, failed_panels, and errors", async () => {
    const client = new FakeClient([], {
      jobs: [
        makeJob(),
        makeJob({
          job_id: "job_101",
          status: "partial_failed",
          source_id: "paper_beta",
          stage: "assemble",
          progress: {
            stage: "assemble",
            stage_index: 8,
            stage_total: 8,
            panels_done: 8,
            panels_total: 10,
            failed_panels: ["fig2_b", "fig4_a"],
            message: "2 panels failed",
            percent: 100,
          },
          error_message: "VLM timeout api_key=sk-secret1234567890",
        }),
      ],
    });
    const controller = await connected(client);

    await controller.submit("/jobs");

    const output = transcript(controller);
    expect(output).toContain("background jobs (2):");
    expect(output).toContain(
      "job_100 [pdf2md] running · source=paper_alpha · stage=panels · panels=4/10 · 45%",
    );
    expect(output).toContain(
      "job_101 [pdf2md] partial_failed · source=paper_beta · stage=assemble · panels=8/10 · failed_panels=2",
    );
    expect(output).toContain("api_key=<redacted>");
    expect(output).not.toContain("sk-secret1234567890");
  });

  it("reports when there are no background jobs", async () => {
    const client = new FakeClient([], { jobs: [] });
    const controller = await connected(client);

    await controller.submit("/jobs");

    expect(transcript(controller)).toContain("no background jobs");
  });

  it("shows detailed status for a background job including failed_panels and next action", async () => {
    const client = new FakeClient([], {
      jobs: [
        makeJob({
          job_id: "job_200",
          status: "partial_failed",
          stage: "assemble",
          progress: {
            stage: "assemble",
            stage_index: 8,
            stage_total: 8,
            panels_done: 7,
            panels_total: 9,
            failed_panels: ["fig1_c", "fig3_a"],
            message: "completed with 2 failed panels",
            percent: 100,
          },
          error_message: "2 panels failed VLM extraction",
        }),
      ],
    });
    const controller = await connected(client);

    await controller.submit("/jobs status job_200");

    const output = transcript(controller);
    expect(output).toContain("job: job_200 (pdf2md) [partial_failed]");
    expect(output).toContain("source: paper_alpha");
    expect(output).toContain("stage: assemble (8/8, 100%)");
    expect(output).toContain("panels: 7/9");
    expect(output).toContain("failed_panels: fig1_c, fig3_a");
    expect(output).toContain("error: 2 panels failed VLM extraction");
    expect(output).toContain("/jobs retry job_200");
    expect(output).toContain("/jobs publish job_200");
  });

  it("handles missing job id and 404 on /jobs status", async () => {
    const client = new FakeClient([], { jobs: [] });
    const controller = await connected(client);

    await controller.submit("/jobs status");
    await controller.submit("/jobs status job_missing");

    const output = transcript(controller);
    expect(output).toContain("usage: /jobs status <job_id>");
    expect(output).toContain("background job not found: job_missing");
  });

  it("submits pdf2md conversion jobs with and without --resume", async () => {
    const client = new FakeClient([], { jobs: [] });
    const controller = await connected(client);

    await controller.submit("/jobs convert paper_one");
    await controller.submit("/jobs convert paper_two --resume");
    await controller.submit("/jobs convert --resume paper_three");
    await controller.submit("/jobs convert");

    expect(client.startedPdf2MdJobs).toEqual([
      { sourceId: "paper_one", resume: false },
      { sourceId: "paper_two", resume: true },
      { sourceId: "paper_three", resume: true },
    ]);
    const output = transcript(controller);
    expect(output).toContain("started pdf2md job job_pdf2md_1 for paper_one");
    expect(output).toContain(
      "started pdf2md job job_pdf2md_2 for paper_two (resume)",
    );
    expect(output).toContain("usage: /jobs convert <source_id> [--resume]");
  });

  it("supports retry, publish, and cancel subcommands", async () => {
    const client = new FakeClient([], {
      jobs: [
        makeJob({ job_id: "job_retry", status: "failed" }),
        makeJob({ job_id: "job_pub", status: "partial_failed" }),
        makeJob({ job_id: "job_cancel", status: "running" }),
      ],
    });
    const controller = await connected(client);

    await controller.submit("/jobs retry job_retry");
    await controller.submit("/jobs publish job_pub");
    await controller.submit("/jobs cancel job_cancel");

    expect(client.retriedJobs).toEqual(["job_retry"]);
    expect(client.publishedJobs).toEqual(["job_pub"]);
    expect(client.cancelledJobs).toEqual(["job_cancel"]);
    const output = transcript(controller);
    expect(output).toContain("retried job job_retry [queued");
    expect(output).toContain("published partial job job_pub (paper_alpha) [succeeded]");
    expect(output).toContain("cancelled job job_cancel [cancelled]");
  });

  it("prints usage for unknown /jobs subcommands", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/jobs unknown");

    expect(transcript(controller)).toContain(
      "usage: /jobs [list|status <job_id>|convert <source_id> [--resume]|retry <job_id>|publish <job_id>|cancel <job_id>]",
    );
  });
});

describe("WAITING_JOB SSE handling and /detach", () => {
  it("handles job_wait_started and background_job_updated without hanging", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "waiting_job",
          waiting_job_id: "job_77",
        },
        { run_id: "run_1", thread_id: "thread_1", status: "succeeded" },
      ],
      {
        events: {
          run_1: [
            {
              run_id: "run_1",
              sequence: 1,
              type: "job_wait_started",
              data: {
                job_id: "job_77",
                source_id: "paper_77",
                stage: "parse",
              },
            },
            {
              run_id: "run_1",
              sequence: 2,
              type: "run_status",
              data: {
                status: "waiting_job",
                waiting_job_id: "job_77",
                job_id: "job_77",
                source_id: "paper_77",
                stage: "parse",
              },
            },
            {
              run_id: "run_1",
              sequence: 3,
              type: "background_job_updated",
              progress: 60,
              data: {
                type: "background_job_updated",
                job_id: "job_77",
                kind: "pdf2md",
                status: "running",
                source_id: "paper_77",
                stage: "panels",
                progress: {
                  stage: "panels",
                  stage_index: 3,
                  stage_total: 8,
                  panels_done: 6,
                  panels_total: 10,
                  failed_panels: [],
                  message: "converting panels",
                  percent: 60,
                },
              },
            },
            {
              run_id: "run_1",
              sequence: 4,
              type: "run_status",
              data: { status: "running" },
            },
            {
              run_id: "run_1",
              sequence: 5,
              type: "final_response",
              message: "Conversion complete and summarized.",
            },
          ],
        },
      },
    );
    const controller = await connected(client);

    await controller.submit("convert paper_77");
    expect(await controller.waitIdle()).toBe(true);

    const output = transcript(controller);
    expect(output).toContain(
      "waiting for background job job_77 source=paper_77 stage=parse (/detach to continue in background)",
    );
    expect(output).toContain(
      "job job_77 source=paper_77 running stage=panels panels=6/10 60%",
    );
    expect(output).toContain("Conversion complete and summarized.");
    expect(controller.state.runStatus).toBe("succeeded");
    expect(controller.state.waitingJobId).toBeNull();
    expect(controller.state.waitingJobStatus).toBe("");
  });

  it("detaches an active WAITING_JOB run via /detach and continues streaming", async () => {
    let releaseStream!: () => void;
    const streamGate = new Promise<void>((resolve) => {
      releaseStream = resolve;
    });

    const client = new FakeClient(
      [
        {
          run_id: "run_1",
          thread_id: "thread_1",
          status: "succeeded",
        },
      ],
      {
        jobs: [makeJob({ job_id: "job_88", source_id: "paper_88" })],
        streamEventsHook: async function* (runId: string) {
          const waitEvent: AgentEvent = {
            run_id: runId,
            sequence: 1,
            type: "job_wait_started",
            data: { job_id: "job_88", source_id: "paper_88", stage: "panels" },
          };
          yield waitEvent;
          await streamGate;
          yield {
            run_id: runId,
            sequence: 2,
            type: "run_status",
            data: { status: "running" },
          };
          yield {
            run_id: runId,
            sequence: 3,
            type: "final_response",
            message: "Continuing while job_88 runs in background.",
          };
        },
      },
    );

    const controller = await connected(client);
    await controller.submit("convert paper_88");

    // Wait until the controller enters waiting_job
    const deadline = Date.now() + 2_000;
    while (
      controller.state.runStatus !== "waiting_job" &&
      Date.now() < deadline
    ) {
      await new Promise((resolve) => setTimeout(resolve, 5));
    }
    expect(controller.state.runStatus).toBe("waiting_job");
    expect(controller.state.waitingJobId).toBe("job_88");

    // Live view displays waiting_job indicator with /detach hint
    const liveLines = buildLiveLines(controller.state, "⠋", 100);
    expect(liveLines.map((line) => line.text).join("\n")).toContain(
      "waiting on job_88 source=paper_88 stage=panels (/detach to continue, Esc to stop)",
    );

    // /jobs still works while waiting_job is active
    await controller.submit("/jobs");
    expect(transcript(controller)).toContain("job_88 [pdf2md] running");

    // /detach detaches the active waiting_job run
    await controller.submit("/detach");
    expect(client.detachedRuns).toEqual(["run_1"]);
    expect(controller.state.waitingJobId).toBeNull();
    expect(transcript(controller)).toContain(
      "detached job wait for run_1; background job continues in background",
    );

    releaseStream();
    expect(await controller.waitIdle()).toBe(true);
    expect(controller.state.runStatus).toBe("succeeded");
    expect(transcript(controller)).toContain(
      "Continuing while job_88 runs in background.",
    );
  });

  it("shows waiting_job in /status serial-gate check and detaches a blocking run", async () => {
    const client = new FakeClient(
      [
        {
          run_id: "run_wait",
          thread_id: "thread_1",
          status: "succeeded",
        },
      ],
      {
        blockingRuns: [
          {
            run_id: "run_wait",
            thread_id: "thread_1",
            status: "waiting_job",
            waiting_job_id: "job_99",
          },
        ],
        events: {
          run_wait: [
            {
              run_id: "run_wait",
              sequence: 1,
              type: "final_response",
              message: "Detached and finished.",
            },
          ],
        },
      },
    );
    const controller = await connected(client);

    await controller.submit("/status");
    expect(transcript(controller)).toContain(
      "blocking run: run_wait (waiting_job, job job_99) - /detach to continue without waiting, /cancel to abandon",
    );

    // Clear blockingRuns after detach so driveRun sees succeeded from runs queue
    const origDetach = client.detachJobWait.bind(client);
    client.detachJobWait = async (runId: string) => {
      const result = await origDetach(runId);
      client.blockingRuns = [];
      return result;
    };

    await controller.submit("/detach");
    expect(await controller.waitIdle()).toBe(true);
    expect(client.detachedRuns).toEqual(["run_wait"]);
    expect(transcript(controller)).toContain("Detached and finished.");
  });

  it("handles /detach when no run is waiting or daemon returns 409", async () => {
    const client = new FakeClient([], {
      detachJobWaitError: new DaemonRequestError(
        "daemon request failed (409): run is not waiting on a background job",
        409,
      ),
    });
    const controller = await connected(client);

    await controller.submit("/detach");
    expect(transcript(controller)).toContain(
      "no run is waiting on a background job",
    );

    await controller.submit("/detach run_other");
    expect(transcript(controller)).toContain("cannot detach run_other:");
  });

  it("documents /jobs and /detach in /help", async () => {
    const client = new FakeClient([]);
    const controller = await connected(client);

    await controller.submit("/help");

    const output = transcript(controller);
    expect(output).toContain("/detach [id]");
    expect(output).toContain("/jobs [list|status|convert|retry|publish|cancel]");
    expect(output).toContain("test-converter");
  });

  it("formats pdf2md_setup jobs without pdf2md panel counters", async () => {
    const client = new FakeClient([], {
      jobs: [
        makeJob({
          job_id: "job_setup_tui",
          kind: "pdf2md_setup",
          status: "running",
          source_id: null,
          stage: "install_deps",
          progress: {
            stage: "install_deps",
            stage_index: 3,
            stage_total: 5,
            panels_done: 0,
            panels_total: 0,
            failed_panels: [],
            message: "Installing pdf2md dependencies (CPU)",
            percent: 45,
          },
        }),
      ],
    });
    const controller = await connected(client);

    await controller.submit("/jobs");
    await controller.submit("/jobs status job_setup_tui");

    const output = transcript(controller);
    expect(output).toContain("job_setup_tui [pdf2md_setup] running · stage=install_deps · 45%");
    expect(output).not.toContain("job_setup_tui [pdf2md_setup] running · source=");
    expect(output).not.toContain("panels: 0/0");
  });
});
