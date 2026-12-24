import { useEffect, useMemo, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { ChevronDown, History, MessageSquareText, Search, Trash2 } from "lucide-react";
import { getJson } from "../../lib/product-api";
import type { AgentThreadEntry } from "../../types";
import { useI18n, type MessageKey } from "../../i18n";

export type ThreadSelection = {
  threadId: string;
  latestRunId: string | null;
};

const THREAD_PAGE_SIZE = 20;
const INTERNAL_THREAD_IDS = new Set(["thread_workspace_edits"]);

const STATUS_LABEL_KEYS: Record<string, MessageKey> = {
  succeeded: "chat.runStatus.succeeded",
  failed: "chat.runStatus.failed",
  unfinished: "chat.runStatus.unfinished",
  cancelled: "chat.runStatus.cancelled",
  rejected: "chat.runStatus.rejected",
  waiting_confirmation: "chat.runStatus.waiting",
  waiting_approval: "chat.runStatus.waiting",
  waiting_job: "chat.runStatus.waitingJob",
  running: "jobs.status.running",
  queued: "jobs.status.queued",
  retrying: "chat.retrying",
  cancelling: "chat.cancelling",
};

export function ThreadList({
  currentThreadId,
  onSelect,
  onDelete,
}: {
  currentThreadId: string | null;
  onSelect: (thread: ThreadSelection) => void;
  onDelete: (threadId: string) => Promise<void>;
}) {
  const { language, t } = useI18n();
  const [expanded, setExpanded] = useState(false);
  const [query, setQuery] = useState("");
  const [visibleLimit, setVisibleLimit] = useState(THREAD_PAGE_SIZE);
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);
  const threads = useQuery({
    queryKey: ["agent-threads"],
    queryFn: () => getJson<AgentThreadEntry[]>("/api/agent/threads?limit=200"),
    refetchInterval: expanded ? 3000 : false,
  });
  useEffect(() => {
    // 展开下拉时立即刷新一次，避免新会话要等 3s 轮询才出现
    if (expanded) {
      void threads.refetch();
    } else {
      setQuery("");
      setVisibleLimit(THREAD_PAGE_SIZE);
      setConfirmDeleteId(null);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [expanded]);

  const userThreads = useMemo(
    () => (threads.data ?? []).filter((entry) => !INTERNAL_THREAD_IDS.has(entry.thread_id)),
    [threads.data],
  );
  const filtered = useMemo(() => {
    const needle = query.trim().toLowerCase();
    if (!needle) return userThreads;
    return userThreads.filter((entry) => {
      const title = (entry.title ?? "").toLowerCase();
      return title.includes(needle) || entry.thread_id.toLowerCase().includes(needle);
    });
  }, [userThreads, query]);
  const items = filtered.slice(0, visibleLimit);
  const hasMore = filtered.length > items.length;

  function statusLabel(status: string | null | undefined): string {
    if (!status) return "";
    const key = STATUS_LABEL_KEYS[status];
    return key ? t(key) : status;
  }

  function runCountLabel(count: number): string {
    if (language === "en" && count === 1) return "1 run";
    return `${count} ${t("threads.runs")}`;
  }

  return (
    <div className="thread-list">
      <button className="thread-list-toggle" onClick={() => setExpanded((value) => !value)}>
        <History size={13} /><span>{t("threads.title")}</span><small>{userThreads.length}</small><ChevronDown size={12} className={expanded ? "open" : ""} />
      </button>
      {expanded && (
        <div className="thread-list-items">
          {userThreads.length > 10 && (
            <label className="thread-list-search">
              <Search size={12} />
              <input
                value={query}
                onChange={(event) => {
                  setQuery(event.target.value);
                  setVisibleLimit(THREAD_PAGE_SIZE);
                }}
                placeholder={t("threads.searchPlaceholder")}
              />
            </label>
          )}
          {threads.isLoading && <span>{t("threads.loading")}</span>}
          {items.length === 0 && !threads.isLoading && <span>{t("threads.empty")}</span>}
          {items.map((thread) => {
            // 标题优先级：会话标题（LLM 命名阶段的落点）> 会话 ID > 未开始占位
            const started = thread.run_count > 0;
            const label = thread.title?.trim()
              || (started ? thread.thread_id.slice(-10) : t("threads.untitled"));
            return (
              <div
                key={thread.thread_id}
                className={`thread-list-item ${thread.thread_id === currentThreadId ? "active" : ""}`}
              >
                <button
                  className="thread-list-select"
                  onClick={() => {
                    onSelect({ threadId: thread.thread_id, latestRunId: thread.latest_run_id });
                    setExpanded(false);
                  }}
                >
                  <MessageSquareText size={13} />
                  <span><strong>{label}</strong><small>{started ? `${statusLabel(thread.latest_status)} · ${runCountLabel(thread.run_count)}` : t("threads.notStarted")}</small></span>
                </button>
                {confirmDeleteId === thread.thread_id ? (
                  <span className="thread-list-confirm">
                    <button
                      type="button"
                      className="thread-list-confirm-yes"
                      onClick={() => {
                        setConfirmDeleteId(null);
                        void onDelete(thread.thread_id).then(() => threads.refetch());
                      }}
                    >
                      {t("threads.confirmDelete")}
                    </button>
                    <button
                      type="button"
                      className="thread-list-confirm-no"
                      onClick={() => setConfirmDeleteId(null)}
                    >
                      {t("threads.cancelDelete")}
                    </button>
                  </span>
                ) : (
                  <button
                    className="thread-list-delete"
                    title={t("threads.delete")}
                    aria-label={t("threads.delete")}
                    onClick={() => setConfirmDeleteId(thread.thread_id)}
                  >
                    <Trash2 size={12} />
                  </button>
                )}
              </div>
            );
          })}
          {hasMore && (
            <button
              type="button"
              className="thread-list-more"
              onClick={() => setVisibleLimit((limit) => limit + THREAD_PAGE_SIZE)}
            >
              {t("threads.showMore").replace("{count}", String(filtered.length - items.length))}
            </button>
          )}
        </div>
      )}
    </div>
  );
}
