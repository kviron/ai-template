"""Search abstraction with markdown-index fallback.

MVP backend for project-level wiki search that can be extended with
LightRAG or other providers later.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
WIKI_DIR = ROOT / "ai-assistant" / "wiki"
CONTENT_DIRS = ("entities", "concepts", "sources", "patterns", "comparisons", "tools")


@dataclass
class SearchResult:
    path: str
    title: str
    score: float
    snippet: str


def _iter_pages() -> Iterable[Path]:
    for dirname in CONTENT_DIRS:
        folder = WIKI_DIR / dirname
        if not folder.exists():
            continue
        for path in folder.rglob("*.md"):
            if path.is_file():
                yield path


def _extract_title(content: str, fallback: str) -> str:
    for line in content.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _score(query: str, content: str) -> float:
    q_tokens = [t for t in query.lower().split() if t]
    if not q_tokens:
        return 0.0
    lower = content.lower()
    hits = sum(lower.count(tok) for tok in q_tokens)
    return float(hits)


def _snippet(content: str, max_len: int = 180) -> str:
    text = " ".join(line.strip() for line in content.splitlines() if line.strip())
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def search(query: str, k: int = 5, scope: str | None = None) -> list[SearchResult]:
    """Search wiki pages via markdown index fallback.

    Args:
        query: Natural language query.
        k: Max results.
        scope: Optional path prefix, e.g. "entities" or "concepts".
    """
    if not query.strip():
        return []

    results: list[SearchResult] = []
    for page in _iter_pages():
        rel = page.relative_to(ROOT).as_posix()
        if scope and scope not in rel:
            continue
        content = page.read_text(encoding="utf-8", errors="ignore")
        score = _score(query, content)
        if score <= 0:
            continue
        results.append(
            SearchResult(
                path=rel,
                title=_extract_title(content, page.stem),
                score=score,
                snippet=_snippet(content),
            )
        )

    results.sort(key=lambda r: r.score, reverse=True)
    return results[:k]

