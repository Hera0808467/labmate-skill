#!/usr/bin/env python3
"""
scholar_search.py — Academic Paper Search Tool for Garden Waste Treatment Research

Searches Semantic Scholar and CrossRef APIs to find relevant academic papers.
Outputs structured results as a human-readable table and/or JSON.

Usage Examples:
    python scholar_search.py --query "garden waste composting" --limit 20
    python scholar_search.py --query "biochar pyrolysis" --limit 10 --json results.json
    python scholar_search.py --bibtex --doi "10.1016/j.biortech.2023.128889"

Dependencies: requests, pandas (optional for table display)
"""

import argparse
import json
import sys
import time
import textwrap
from typing import Any, Dict, List, Optional

try:
    import requests
except ImportError:
    print("ERROR: 'requests' library is required. Install via: pip install requests")
    sys.exit(1)


# ---------------------------------------------------------------------------
# API interaction helpers
# ---------------------------------------------------------------------------

SEMANTIC_SCHOLAR_API = "https://api.semanticscholar.org/graph/v1/paper/search"
CROSSREF_API = "https://api.crossref.org/works"
CROSSREF_DOI_API = "https://api.crossref.org/works/{doi}"

# Fields we request from Semantic Scholar
S2_FIELDS = (
    "title,authors,year,venue,abstract,externalIds,citationCount,"
    "publicationTypes,journal,url"
)


def _safe_get(url: str, params: Optional[dict] = None,
              headers: Optional[dict] = None, timeout: int = 30) -> Optional[dict]:
    """Execute a GET request with error handling and return JSON or None."""
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=timeout)
        if resp.status_code == 429:
            # Rate-limited — wait and retry once
            wait = int(resp.headers.get("Retry-After", 3))
            print(f"  [rate-limited] Waiting {wait}s before retry …")
            time.sleep(wait)
            resp = requests.get(url, params=params, headers=headers, timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as exc:
        print(f"  [warning] Request to {url} failed: {exc}")
        return None


# ---------------------------------------------------------------------------
# Semantic Scholar search
# ---------------------------------------------------------------------------

def search_semantic_scholar(query: str, limit: int = 20,
                            offset: int = 0) -> List[Dict[str, Any]]:
    """
    Search Semantic Scholar for papers matching *query*.

    Returns a list of paper dicts with normalized keys.
    """
    params = {
        "query": query,
        "limit": min(limit, 100),  # API max is 100 per request
        "offset": offset,
        "fields": S2_FIELDS,
    }
    data = _safe_get(SEMANTIC_SCHOLAR_API, params=params)
    if data is None or "data" not in data:
        return []

    results: List[Dict[str, Any]] = []
    for paper in data["data"]:
        authors = [a.get("name", "") for a in (paper.get("authors") or [])]
        ext_ids = paper.get("externalIds") or {}
        journal_info = paper.get("journal") or {}
        results.append({
            "title": paper.get("title", "N/A"),
            "authors": authors,
            "year": paper.get("year"),
            "journal": journal_info.get("name") or paper.get("venue", "N/A"),
            "abstract": paper.get("abstract", ""),
            "doi": ext_ids.get("DOI", ""),
            "citation_count": paper.get("citationCount", 0),
            "url": paper.get("url", ""),
            "source": "Semantic Scholar",
        })
    return results


# ---------------------------------------------------------------------------
# CrossRef search (fallback)
# ---------------------------------------------------------------------------

def search_crossref(query: str, limit: int = 20) -> List[Dict[str, Any]]:
    """
    Search CrossRef for papers matching *query*.

    Used as a fallback when Semantic Scholar returns too few results.
    """
    params = {
        "query": query,
        "rows": min(limit, 100),
        "sort": "relevance",
        "order": "desc",
        "select": "DOI,title,author,published-print,container-title,"
                  "abstract,is-referenced-by-count,URL",
    }
    headers = {
        "User-Agent": "LabMate-Scholar/1.0 (mailto:labmate@example.com)",
    }
    data = _safe_get(CROSSREF_API, params=params, headers=headers)
    if data is None:
        return []

    items = data.get("message", {}).get("items", [])
    results: List[Dict[str, Any]] = []
    for item in items:
        # Parse author names
        raw_authors = item.get("author", [])
        authors = []
        for a in raw_authors:
            given = a.get("given", "")
            family = a.get("family", "")
            authors.append(f"{given} {family}".strip())

        # Parse year from date-parts
        year = None
        pub_date = item.get("published-print") or item.get("published-online")
        if pub_date and pub_date.get("date-parts"):
            parts = pub_date["date-parts"][0]
            if parts:
                year = parts[0]

        title_list = item.get("title", [])
        title = title_list[0] if title_list else "N/A"

        container = item.get("container-title", [])
        journal = container[0] if container else "N/A"

        # CrossRef sometimes wraps abstract in JATS XML tags — strip simply
        abstract_raw = item.get("abstract", "")
        if abstract_raw:
            import re
            abstract_raw = re.sub(r"<[^>]+>", "", abstract_raw).strip()

        results.append({
            "title": title,
            "authors": authors,
            "year": year,
            "journal": journal,
            "abstract": abstract_raw,
            "doi": item.get("DOI", ""),
            "citation_count": item.get("is-referenced-by-count", 0),
            "url": item.get("URL", ""),
            "source": "CrossRef",
        })
    return results


# ---------------------------------------------------------------------------
# BibTeX generation from DOI
# ---------------------------------------------------------------------------

def generate_bibtex_from_doi(doi: str) -> Optional[str]:
    """
    Fetch BibTeX for a single DOI from CrossRef content negotiation.

    Returns the BibTeX string or None on failure.
    """
    url = f"https://doi.org/{doi}"
    headers = {"Accept": "application/x-bibtex"}
    try:
        resp = requests.get(url, headers=headers, timeout=20,
                            allow_redirects=True)
        resp.raise_for_status()
        return resp.text.strip()
    except requests.exceptions.RequestException as exc:
        print(f"  [warning] Could not fetch BibTeX for DOI {doi}: {exc}")
        return None


def generate_bibtex_entries(papers: List[Dict[str, Any]]) -> str:
    """
    Build a BibTeX string for all papers that have a DOI.
    Falls back to a manually constructed entry when DOI lookup fails.
    """
    entries: List[str] = []
    for idx, paper in enumerate(papers, start=1):
        doi = paper.get("doi", "")
        if doi:
            bib = generate_bibtex_from_doi(doi)
            if bib:
                entries.append(bib)
                continue
        # Manual fallback
        key = f"paper{idx}_{paper.get('year', 'XXXX')}"
        authors_str = " and ".join(paper.get("authors", ["Unknown"]))
        entry = (
            f"@article{{{key},\n"
            f"  title  = {{{paper.get('title', 'N/A')}}},\n"
            f"  author = {{{authors_str}}},\n"
            f"  year   = {{{paper.get('year', '')}}},\n"
            f"  journal = {{{paper.get('journal', '')}}},\n"
            f"  doi    = {{{doi}}}\n"
            f"}}"
        )
        entries.append(entry)
    return "\n\n".join(entries)


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_table(papers: List[Dict[str, Any]]) -> None:
    """Print search results as a formatted table to stdout."""
    if not papers:
        print("No results found.")
        return

    sep = "=" * 110
    print(f"\n{sep}")
    print(f"{'#':<4} {'Year':<6} {'Cited':<7} {'Title':<60} {'Journal':<30}")
    print(sep)
    for idx, p in enumerate(papers, 1):
        title = textwrap.shorten(p["title"] or "N/A", width=58, placeholder="…")
        journal = textwrap.shorten(p["journal"] or "N/A", width=28, placeholder="…")
        year = p["year"] if p["year"] else "N/A"
        cites = p["citation_count"] if p["citation_count"] is not None else "?"
        print(f"{idx:<4} {str(year):<6} {str(cites):<7} {title:<60} {journal:<30}")

        # Print authors on a second line
        authors_str = ", ".join(p["authors"][:5])
        if len(p["authors"]) > 5:
            authors_str += f" … (+{len(p['authors']) - 5} more)"
        print(f"     Authors: {authors_str}")

        # Print DOI if available
        if p.get("doi"):
            print(f"     DOI: {p['doi']}")

        # Print a snippet of the abstract
        if p.get("abstract"):
            snippet = textwrap.shorten(p["abstract"], width=100, placeholder="…")
            print(f"     Abstract: {snippet}")
        print("-" * 110)
    print(f"Total: {len(papers)} result(s)\n")


def save_json(papers: List[Dict[str, Any]], filepath: str) -> None:
    """Save search results to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as fh:
        json.dump(papers, fh, ensure_ascii=False, indent=2)
    print(f"Results saved to {filepath}")


# ---------------------------------------------------------------------------
# Main search orchestrator
# ---------------------------------------------------------------------------

def search(query: str, limit: int = 20) -> List[Dict[str, Any]]:
    """
    Search for papers using Semantic Scholar first, then CrossRef as fallback.

    If Semantic Scholar returns fewer than *limit* results, the remaining quota
    is filled from CrossRef (duplicates by DOI are removed).
    """
    print(f"Searching Semantic Scholar for: \"{query}\" (limit={limit}) …")
    results = search_semantic_scholar(query, limit=limit)
    print(f"  → {len(results)} result(s) from Semantic Scholar")

    if len(results) < limit:
        remaining = limit - len(results)
        print(f"Searching CrossRef for {remaining} more result(s) …")
        cr_results = search_crossref(query, limit=remaining)
        print(f"  → {len(cr_results)} result(s) from CrossRef")

        # De-duplicate by DOI
        existing_dois = {p["doi"] for p in results if p["doi"]}
        for paper in cr_results:
            if paper["doi"] and paper["doi"] in existing_dois:
                continue
            results.append(paper)
            existing_dois.add(paper["doi"])

    return results[:limit]


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Academic paper search tool for garden waste treatment research.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              python scholar_search.py --query "garden waste composting" --limit 20
              python scholar_search.py --query "biochar" --json results.json --bibtex
              python scholar_search.py --doi "10.1016/j.biortech.2023.128889" --bibtex
        """),
    )
    parser.add_argument(
        "--query", "-q", type=str,
        help="Search query string (e.g. 'garden waste composting')",
    )
    parser.add_argument(
        "--limit", "-n", type=int, default=20,
        help="Maximum number of results (default: 20, max 100)",
    )
    parser.add_argument(
        "--json", type=str, metavar="FILE",
        help="Save results to JSON file",
    )
    parser.add_argument(
        "--bibtex", action="store_true",
        help="Generate and print BibTeX entries for found papers",
    )
    parser.add_argument(
        "--bibtex-file", type=str, metavar="FILE",
        help="Save BibTeX entries to a .bib file",
    )
    parser.add_argument(
        "--doi", type=str,
        help="Fetch BibTeX for a single DOI (no search performed)",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    # Single-DOI BibTeX mode
    if args.doi:
        print(f"Fetching BibTeX for DOI: {args.doi}")
        bib = generate_bibtex_from_doi(args.doi)
        if bib:
            print(bib)
            if args.bibtex_file:
                with open(args.bibtex_file, "a", encoding="utf-8") as fh:
                    fh.write(bib + "\n\n")
                print(f"BibTeX appended to {args.bibtex_file}")
        else:
            print("Could not retrieve BibTeX for the given DOI.")
        return

    # Query mode — a query is required
    if not args.query:
        parser.error("--query is required unless --doi is used")

    papers = search(args.query, limit=args.limit)

    # Human-readable table
    print_table(papers)

    # JSON output
    if args.json:
        save_json(papers, args.json)

    # BibTeX generation
    if args.bibtex or args.bibtex_file:
        print("\nGenerating BibTeX entries (this may take a moment) …")
        bib_str = generate_bibtex_entries(papers)
        if args.bibtex:
            print("\n" + bib_str)
        if args.bibtex_file:
            with open(args.bibtex_file, "w", encoding="utf-8") as fh:
                fh.write(bib_str + "\n")
            print(f"BibTeX saved to {args.bibtex_file}")


if __name__ == "__main__":
    main()
