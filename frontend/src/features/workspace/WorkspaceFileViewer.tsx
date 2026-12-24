import { useEffect, useRef, useState } from "react";
import { ExternalLink, Pencil, Save, X } from "lucide-react";
import { getText, postJson } from "../../lib/product-api";
import { apiUrl } from "../../runtime";
import { useI18n } from "../../i18n";
import { MarkdownReader } from "../wiki/MarkdownReader";
import type { WorkspaceTreeEntry } from "./WorkspaceFileBrowser";

const SYSTEM_OWNED_FILES = new Set([
  "overview.md",
  "statistics.md",
  "log.md",
  "audit_report.md",
  "lineage_tree.md",
  "feature_index.json",
]);

const LARGE_MARKDOWN_CHAR_LIMIT = 60_000;
const LARGE_MARKDOWN_PREVIEW_CHARS = 36_000;

function stripMarkdownFrontmatter(raw: string): string {
  if (!raw.startsWith("---")) return raw;
  const match = raw.match(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/);
  return match ? raw.slice(match[0].length) : raw;
}

function previewSlice(text: string, limit: number): string {
  if (text.length <= limit) return text;
  const cut = text.lastIndexOf("\n\n", limit);
  return text.slice(0, cut > limit * 0.5 ? cut : limit);
}

type Props = {
  entry: WorkspaceTreeEntry;
  refreshSignal?: number;
  initialEditing?: boolean;
  onCancelEdit?: () => void;
  onStagedEdit?: (diffId: string) => void;
  onOpenDiffs?: () => void;
  onWikiLink?: (pageId: string) => void;
};

/**
 * 工作区文件查看器：md 用 MarkdownReader 渲染、txt 等宽文本、PDF 内嵌 + 降级、
 * 二进制外部打开；md/txt（系统托管文件除外）支持受控编辑（提交后走 pending diff 审批）。
 */
export function WorkspaceFileViewer({
  entry,
  refreshSignal = 0,
  initialEditing = false,
  onCancelEdit,
  onStagedEdit,
  onOpenDiffs,
  onWikiLink,
}: Props) {
  const { t } = useI18n();
  const [content, setContent] = useState<string | null>(null);
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);
  const [stagedDiffId, setStagedDiffId] = useState<string | null>(null);
  const [confirmDiscard, setConfirmDiscard] = useState(false);
  const [showFullLargeFile, setShowFullLargeFile] = useState(false);
  const preserveNoticeOnRefreshRef = useRef(false);
  const initialEditAppliedForPathRef = useRef<string | null>(null);
  const normalizedPath = entry.path.replace(/\\/g, "/");
  const isSystemOwned = SYSTEM_OWNED_FILES.has(normalizedPath);
  const canEdit = /\.(md|txt)$/i.test(normalizedPath) && !isSystemOwned;

  useEffect(() => {
    if (!initialEditing) {
      initialEditAppliedForPathRef.current = null;
    } else if (canEdit && content !== null && initialEditAppliedForPathRef.current !== entry.path) {
      initialEditAppliedForPathRef.current = entry.path;
      setDraft(content);
      setConfirmDiscard(false);
      setEditing(true);
    }
  }, [initialEditing, canEdit, content, entry.path]);

  useEffect(() => {
    const keepNotice = preserveNoticeOnRefreshRef.current;
    preserveNoticeOnRefreshRef.current = false;
    setConfirmDiscard(false);
    if (!keepNotice) {
      setContent(null);
      setEditing(false);
      setNotice(null);
      setStagedDiffId(null);
      setShowFullLargeFile(false);
    }
    if (entry.type === "pdf" || entry.type === "binary") return;
    let active = true;
    getText(`/api/workspace/file?path=${encodeURIComponent(entry.path)}`)
      .then((loaded) => {
        if (!active) return;
        setContent(loaded);
        if (
          initialEditing &&
          canEdit &&
          !keepNotice &&
          initialEditAppliedForPathRef.current !== entry.path
        ) {
          initialEditAppliedForPathRef.current = entry.path;
          setDraft(loaded);
          setEditing(true);
        }
      })
      .catch((cause) => {
        if (active) setNotice(`${t("viewer.readFailed")}: ${String(cause)}`);
      });
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [entry.path, entry.type, refreshSignal]);

  async function saveEdit() {
    setBusy(true);
    setNotice(null);
    setStagedDiffId(null);
    setConfirmDiscard(false);
    try {
      const result = await postJson<{ pending_diff_id?: string }>("/api/workspace/edit", {
        path: entry.path,
        content: draft,
      });
      preserveNoticeOnRefreshRef.current = true;
      setEditing(false);
      setContent(draft);
      setStagedDiffId(result.pending_diff_id ?? "staged");
      setNotice(result.pending_diff_id ? `${t("viewer.editSubmitted")} (${result.pending_diff_id})` : t("viewer.editSubmitted"));
      onStagedEdit?.(result.pending_diff_id ?? "");
    } catch (cause) {
      setNotice(`${t("viewer.editFailed")}: ${String(cause)}`);
    } finally {
      setBusy(false);
    }
  }

  function exitEditing() {
    setConfirmDiscard(false);
    if (initialEditing && onCancelEdit) {
      onCancelEdit();
    } else {
      setEditing(false);
    }
  }

  function handleCancelClick() {
    if (draft !== (content ?? "") && !confirmDiscard) {
      setConfirmDiscard(true);
      return;
    }
    exitEditing();
  }

  const fileUrl = apiUrl(`/api/workspace/file?path=${encodeURIComponent(entry.path)}`);

  return (
    <div className="workspace-viewer">
      <div className="workspace-viewer-toolbar">
        <strong>{entry.path}</strong>
        <span className="workspace-viewer-type">{entry.type.toUpperCase()}</span>
        {canEdit && !editing && (
          <button onClick={() => { setDraft(content ?? ""); setConfirmDiscard(false); setEditing(true); }} title={t("viewer.edit")}>
            <Pencil size={13} /> {t("viewer.edit")}
          </button>
        )}
      </div>
      {notice && (
        <div className="workspace-notice">
          <span>{notice}</span>
          {stagedDiffId && onOpenDiffs && (
            <button type="button" className="inline-settings-jump" onClick={onOpenDiffs}>
              {t("diff.reviewAction")}
            </button>
          )}
        </div>
      )}
      {entry.type === "pdf" && (
        <div className="workspace-pdf-wrap">
          <object data={fileUrl} type="application/pdf" className="workspace-pdf-object">
            <p>{t("viewer.pdfNotEmbeddable")}</p>
            <a href={fileUrl} target="_blank" rel="noreferrer"><ExternalLink size={13} /> {t("viewer.openExternally")}</a>
          </object>
        </div>
      )}
      {entry.type === "binary" && (
        <div className="workspace-binary">
          <p>{t("viewer.binaryNotPreviewable")}</p>
          <a href={fileUrl} target="_blank" rel="noreferrer"><ExternalLink size={13} /> {t("viewer.openExternally")}</a>
        </div>
      )}
      {(entry.type === "md" || entry.type === "txt") && (
        editing ? (
          <>
            <textarea
              className="workspace-editor"
              value={draft}
              onChange={(event) => { setDraft(event.target.value); setConfirmDiscard(false); }}
              rows={18}
            />
            <div className="workspace-editor-actions">
              {confirmDiscard ? (
                <>
                  <span className="inline-confirm-text">{t("viewer.discardConfirm")}</span>
                  <button className="danger-confirm" onClick={exitEditing}><X size={13} /> {t("viewer.discard")}</button>
                  <button onClick={() => setConfirmDiscard(false)}>{t("viewer.keepEditing")}</button>
                </>
              ) : (
                <>
                  <button onClick={() => void saveEdit()} disabled={busy}><Save size={13} /> {busy ? t("viewer.submitting") : t("viewer.saveAndSubmit")}</button>
                  <button onClick={handleCancelClick}><X size={13} /> {t("viewer.cancel")}</button>
                </>
              )}
            </div>
          </>
        ) : content !== null ? (
          entry.type === "md"
            ? (() => {
                const body = stripMarkdownFrontmatter(content);
                const isLarge = body.length > LARGE_MARKDOWN_CHAR_LIMIT && !showFullLargeFile;
                const rendered = isLarge ? previewSlice(body, LARGE_MARKDOWN_PREVIEW_CHARS) : body;
                return (
                  <>
                    {isLarge && (
                      <div className="workspace-large-file-banner">
                        <span>{t("viewer.largeFileTruncated")} ({Math.round(content.length / 1024)} KB)</span>
                        <button type="button" onClick={() => setShowFullLargeFile(true)}>{t("viewer.showFullFile")}</button>
                      </div>
                    )}
                    <MarkdownReader markdown={rendered} onWikiLink={onWikiLink} />
                  </>
                );
              })()
            : <pre className="workspace-text">{content}</pre>
        ) : null
      )}
    </div>
  );
}
