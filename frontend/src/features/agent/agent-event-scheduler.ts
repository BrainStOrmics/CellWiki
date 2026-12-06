import type { AgentEvent, AgentRunStatus } from "../../types";
import { terminalAgentStatuses } from "./run-status";

/** 流式平滑层：把 SSE 事件的**聊天渲染**按 rAF 自适应投放。
 *
 * 每条 delta 都直接 setState，会让 reducer 与 React 渲染跟着网络节奏跑：模型吐字密时
 * 一帧内十几次重排，稀时又完全没有合批。这里只排队渲染这一步，事件的其他副作用
 * （busy、活动标签、串行门禁出口）仍由调用方同步执行，所以对外语义不变。
 *
 * 判据是"终态前最后一段 delta 不丢字"：任何让 UI 进入稳定态的时刻都必须先投完积压，
 * 由调用方在这些点上调用 flush()。`flushesChatImmediately` 是其中事件驱动的那部分。
 */
export type AgentEventScheduler = {
  /** 排队一次聊天渲染；同一帧内严格按入队顺序投放。 */
  enqueue(apply: () => void): void;
  /** 立即投完积压并取消未跑的帧回调。 */
  flush(): void;
  /** 放弃积压并取消帧回调（卸载时用，此时已经没有可渲染的视图）。 */
  dispose(): void;
  /** 仍在排队的渲染次数。 */
  pending(): number;
};

/** 积压的目标投放帧数：缓冲短时逐帧细投（打字机效果），长时按比例追。 */
const DRAIN_FRAMES = 6;
/** 积压超过这个量就一次投完，避免追赶速度永远低于到达速度。 */
const COALESCE_ALL = 96;

export function createAgentEventScheduler(
  schedule: (frame: () => void) => number = (frame) => window.requestAnimationFrame(frame),
  cancel: (handle: number) => void = (handle) => window.cancelAnimationFrame(handle),
): AgentEventScheduler {
  const queue: Array<() => void> = [];
  let head = 0;
  let frame: number | null = null;

  function size(): number {
    return queue.length - head;
  }

  function compactIfEmpty(): void {
    if (head >= queue.length) {
      queue.length = 0;
      head = 0;
    } else if (head >= 256 && head * 2 >= queue.length) {
      queue.splice(0, head);
      head = 0;
    }
  }

  function drain() {
    frame = null;
    try {
      const remaining = size();
      const batch = remaining >= COALESCE_ALL
        ? remaining
        : Math.max(1, Math.ceil(remaining / DRAIN_FRAMES));
      for (let index = 0; index < batch; index += 1) {
        if (head >= queue.length) break;
        const apply = queue[head];
        head += 1;
        apply?.();
      }
      compactIfEmpty();
    } finally {
      // 某次渲染抛错也不能让队列永久停摆：剩下的继续排队等下一帧。
      if (size() > 0 && frame === null) frame = schedule(drain);
    }
  }

  return {
    enqueue(apply) {
      queue.push(apply);
      if (frame === null) frame = schedule(drain);
    },
    flush() {
      if (frame !== null) {
        cancel(frame);
        frame = null;
      }
      while (head < queue.length) {
        const apply = queue[head];
        head += 1;
        apply?.();
      }
      queue.length = 0;
      head = 0;
    },
    dispose() {
      if (frame !== null) {
        cancel(frame);
        frame = null;
      }
      queue.length = 0;
      head = 0;
    },
    pending: () => size(),
  };
}

/** 必须先投完积压再处理的事件：这之后 UI 进入稳定态（回答定稿、SSE 结束、问题卡挂载），
 *  缓冲里的最后一段 delta 若还没落地，终态画面就会少字。 */
export function flushesChatImmediately(event: AgentEvent): boolean {
  if (
    event.type === "final_response"
    || event.type === "task_confirmation_required"
    || event.type === "job_wait_started"
  ) {
    return true;
  }
  return (
    event.type === "run_status"
    && (
      terminalAgentStatuses.has(event.data.status as AgentRunStatus)
      || event.data.status === "waiting_job"
    )
  );
}
