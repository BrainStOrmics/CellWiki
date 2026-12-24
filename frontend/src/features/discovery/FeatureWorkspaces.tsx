import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Search, X } from "lucide-react";
import { getJson } from "../../lib/product-api";
import type { SearchResult } from "../../types";
import { useI18n } from "../../i18n";
import { HighlightedSnippet } from "../search/CommandPalette";

type OpenResult = (result: SearchResult) => void;

export function SearchWorkspace({
  onOpen,
  query: controlledQuery,
  onQueryChange,
}: {
  onOpen: OpenResult;
  query?: string;
  onQueryChange?: (next: string) => void;
}) {
  const { t } = useI18n();
  const [localQuery, setLocalQuery] = useState("");
  const query = controlledQuery !== undefined ? controlledQuery : localQuery;
  const setQuery = (next: string) => {
    if (controlledQuery === undefined) setLocalQuery(next);
    onQueryChange?.(next);
  };
  const trimmed = query.trim();
  const results = useQuery({
    queryKey: ["search-workspace", trimmed],
    queryFn: () => getJson<SearchResult[]>(`/api/search?q=${encodeURIComponent(trimmed)}&limit=80`),
    enabled: trimmed.length > 0,
  });
  return (
    <div className="feature-workspace">
      <header className="feature-header"><div><Search size={17} /><span><strong>{t("search.title")}</strong><small>{t("search.subtitle")}</small></span></div></header>
      <label className="feature-search">
        <Search size={15} />
        <input value={query} onChange={(event) => setQuery(event.target.value)} autoFocus placeholder={t("search.placeholder")} />
        {query && (
          <button type="button" className="feature-search-clear" onClick={() => setQuery("")} aria-label={t("common.close")}>
            <X size={14} />
          </button>
        )}
      </label>
      {!results.isFetching && trimmed && results.data && results.data.length > 0 && (
        <div className="feature-result-count">
          {t("search.resultCount").replace("{count}", String(results.data.length))}
        </div>
      )}
      <div className="feature-list">
        {results.isFetching && <div className="feature-state">{t("search.loading")}</div>}
        {results.isError && <div className="feature-state error">{t("search.error")}</div>}
        {!results.isFetching && trimmed && results.data?.length === 0 && <div className="feature-state">{t("search.empty")}</div>}
        {results.data?.map((item) => (
          <button className="feature-result" key={item.document_id} onClick={() => onOpen(item)}>
            <span className={`result-type ${item.type}`}>{item.type}</span>
            <span><strong>{item.title}</strong><HighlightedSnippet value={item.snippet} query={trimmed} /></span>
            <em>{item.locator || item.page_id || item.source_id}</em>
          </button>
        ))}
      </div>
    </div>
  );
}
