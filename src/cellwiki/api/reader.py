# =============================================================================
# Wiki 读取器 —— 产品 API 和查询智能体使用的只读投影查询
# =============================================================================
# WikiReader 提供对已发布 Wiki 页面的只读访问，包括页面读取、目录树
# 获取和全文搜索功能。所有操作均基于文件系统上的 Markdown 文件，
# 不涉及任何数据库或网络调用。
# =============================================================================

"""Read-only projection queries used by the Product API and Query Agent."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


# 页面 ID 格式验证：字母数字开头，允许下划线和连字符，最长 128 字符
_PAGE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$")

# ---------------------------------------------------------------------------
# WikiReader —— Wiki 页面读取器
# 提供对已发布 Wiki 页面的只读访问，包括页面读取、目录树和全文搜索。
# 所有操作基于文件系统上的 Markdown 文件，不涉及数据库或网络调用。
# 页面 ID 使用正则验证，防止路径遍历攻击。
# 搜索使用简单的子串匹配，返回匹配页面和摘要片段。
# ---------------------------------------------------------------------------
class WikiReader:
    def __init__(self, project_root: Path):
        self.project_root = Path(project_root).resolve()
        # Wiki 页面分布在 wiki/ 下的任意子目录（cell_types/、diseases/、marker_genes/ 等）
        self.wiki_dir = self.project_root / "wiki"

    def _iter_pages(self) -> list[Path]:
        """wiki/ 下全部 Markdown 页面的稳定排序路径（递归扫描子目录）。"""
        if not self.wiki_dir.is_dir():
            return []
        return sorted(self.wiki_dir.rglob("*.md"))

    def _iter_valid_pages(self) -> list[tuple[str, Path]]:
        """返回去重且通过路径边界校验的 (page_id, resolved_path) 列表。"""
        if not self.wiki_dir.is_dir():
            return []
        wiki_root = self.wiki_dir.resolve()
        items: list[tuple[str, Path]] = []
        seen: set[str] = set()
        for path in self._iter_pages():
            page_id = path.stem
            if page_id in seen or not _PAGE_ID.fullmatch(page_id):
                continue
            resolved = path.resolve()
            if wiki_root not in resolved.parents:
                continue
            seen.add(page_id)
            items.append((page_id, resolved))
        return items

    def page_count(self) -> int:
        """返回已发布 Wiki 页面总数（不读取文件内容）。"""
        return len(self._iter_valid_pages())

    def read_page(self, page_id: str) -> dict:
        """读取单个页面，返回前端元数据和 Markdown 内容。"""
        path = self._page_path(page_id)
        if not path.exists():
            raise FileNotFoundError(page_id)
        raw = path.read_text(encoding="utf-8")
        frontmatter, markdown = self._split_frontmatter(raw)
        return {
            "page_id": page_id,
            "path": path.relative_to(self.project_root).as_posix(),
            "frontmatter": frontmatter,
            "markdown": markdown,
        }

    def tree(self) -> list[dict]:
        """返回页面目录树（页面 ID、标题、路径）；page_id 同名时按稳定排序保留第一个。"""
        result = []
        for page_id, resolved in self._iter_valid_pages():
            result.append(
                {
                    "page_id": page_id,
                    "title": self._read_display_name(resolved, page_id),
                    "path": resolved.relative_to(self.project_root).as_posix(),
                }
            )
        return result

    @staticmethod
    def _clean_snippet_text(text: str) -> str:
        """Strip Markdown syntax noise for search snippet presentation without emitting HTML."""
        cleaned = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
        cleaned = re.sub(r"\[\[([^\]]+)\]\]", r"\1", cleaned)
        cleaned = re.sub(r"(?m)^\s{0,3}(?:#{1,6}|>+|-|\*|\+)\s+", "", cleaned)
        cleaned = re.sub(r"(\*\*|__|~~|`)", "", cleaned)
        return re.sub(r"\s+", " ", cleaned).strip()

    def search(self, query: str, limit: int = 20) -> list[dict]:
        """全文搜索：在页面内容中查找查询字符串，按匹配次数排序返回匹配页面与上下文摘要。"""
        query = query.strip().lower()
        if not query:
            return []
        matches: list[tuple[dict[str, str | int], dict]] = []
        for page_id, path in self._iter_valid_pages():
            raw = path.read_text(encoding="utf-8")
            haystack = raw.lower()
            if query not in haystack:
                continue
            frontmatter, body = self._split_frontmatter(raw)
            body_clean = self._clean_snippet_text(body)
            body_lower = body_clean.lower()
            if query in body_lower:
                snippet_source = body_clean
                index = body_lower.index(query)
            else:
                # Query matched only in frontmatter metadata; strip --- fences for display.
                clean_raw = re.sub(r"^---\s*\n|\n---\s*(?:\n|$)", "\n", raw).strip()
                snippet_source = self._clean_snippet_text(clean_raw)
                index = snippet_source.lower().find(query)
                if index < 0:
                    index = 0
            # 提取匹配位置周围的上下文作为摘要，让命中词居中落在可见前段
            start = max(0, index - 45)
            end = min(len(snippet_source), index + len(query) + 120)
            snippet = snippet_source[start:end].strip()
            if start > 0:
                snippet = f"…{snippet}"
            if end < len(snippet_source):
                snippet = f"{snippet}…"
            matches.append(
                (
                    {
                        "page_id": page_id,
                        "score": haystack.count(query),   # 匹配次数作为分数
                        "snippet": snippet,
                    },
                    frontmatter,
                )
            )
        # 按分数降序排列，取前 limit 个后组装标题
        top_matches = sorted(
            matches,
            key=lambda pair: (-int(pair[0]["score"]), str(pair[0]["page_id"])),
        )[:limit]
        results: list[dict] = []
        for item, frontmatter in top_matches:
            title = (
                (frontmatter.get("display_name") or frontmatter.get("title"))
                if isinstance(frontmatter, dict)
                else None
            )
            results.append({**item, "title": str(title or item["page_id"])})
        return results

    # 验证页面 ID 并返回安全的文件路径
    # 防止路径遍历攻击：验证 ID 格式并检查路径是否在 wiki/ 下
    def _page_path(self, page_id: str) -> Path:
        if not _PAGE_ID.fullmatch(page_id):
            raise FileNotFoundError(page_id)
        wiki_root = self.wiki_dir.resolve()
        for path in self._iter_pages():
            if path.stem != page_id:
                continue
            resolved = path.resolve()
            # 安全检查：确保解析后的路径仍在 wiki/ 下
            if wiki_root not in resolved.parents:
                continue
            return resolved
        raise FileNotFoundError(page_id)

    @classmethod
    def _read_display_name(cls, path: Path, default: str) -> str:
        """仅读取文件头部的 YAML frontmatter 提取 display_name，避免扫描正文。"""
        header_lines: list[str] = []
        with path.open("r", encoding="utf-8") as handle:
            first = handle.readline()
            if not first.startswith("---"):
                return default
            header_lines.append(first)
            for line in handle:
                header_lines.append(line)
                if "---" in line:
                    break
        frontmatter, _ = cls._split_frontmatter("".join(header_lines))
        if isinstance(frontmatter, dict):
            display_name = frontmatter.get("display_name") or frontmatter.get("title")
            if display_name:
                return str(display_name)
        return default

    @staticmethod
    def _split_frontmatter(raw: str) -> tuple[dict, str]:
        """解析 YAML 前端元数据。"""
        if not raw.startswith("---"):
            return {}, raw
        parts = raw.split("---", 2)
        if len(parts) != 3:
            return {}, raw
        loaded = yaml.load(parts[1], Loader=_YAML_LOADER)
        return (loaded if isinstance(loaded, dict) else {}), parts[2].lstrip("\r\n")
