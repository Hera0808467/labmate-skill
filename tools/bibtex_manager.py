#!/usr/bin/env python3
"""
bibtex_manager.py — BibTeX Reference Manager for Garden Waste Treatment Research

Manage BibTeX reference libraries: add entries from DOI, search/filter,
merge files, validate syntax, and export formatted reference lists.

Features:
    - Add entry from DOI (auto-fetch metadata from CrossRef)
    - Add entry manually via CLI flags
    - Search / filter entries by keyword, author, year range
    - Merge multiple .bib files with duplicate detection
    - Validate BibTeX syntax
    - Export formatted reference list (APA, GB/T 7714)

Usage Examples:
    python bibtex_manager.py --add-doi "10.1016/j.biortech.2023.128889" --bibfile refs.bib
    python bibtex_manager.py --search "composting" --bibfile refs.bib
    python bibtex_manager.py --filter-author "Zhang" --bibfile refs.bib
    python bibtex_manager.py --merge file1.bib file2.bib --output merged.bib
    python bibtex_manager.py --validate --bibfile refs.bib
    python bibtex_manager.py --export apa --bibfile refs.bib --output references.txt

Dependencies: requests, re (stdlib)
"""

import argparse
import json
import re
import sys
import textwrap
from collections import OrderedDict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    import requests
except ImportError:
    print("ERROR: 'requests' is required. Install via: pip install requests")
    sys.exit(1)


# ---------------------------------------------------------------------------
# BibTeX entry data structure
# ---------------------------------------------------------------------------

class BibEntry:
    """Represents a single BibTeX entry."""

    def __init__(self, entry_type: str = "article", cite_key: str = "",
                 fields: Optional[Dict[str, str]] = None):
        self.entry_type = entry_type.lower()
        self.cite_key = cite_key
        self.fields: Dict[str, str] = fields or OrderedDict()

    def __repr__(self) -> str:
        return f"BibEntry({self.entry_type}, {self.cite_key})"

    def get(self, key: str, default: str = "") -> str:
        return self.fields.get(key, default)

    def to_bibtex(self) -> str:
        """Serialize back to a BibTeX string."""
        lines = [f"@{self.entry_type}{{{self.cite_key},"]
        for key, value in self.fields.items():
            # Wrap value in braces unless it's purely numeric
            if value.isdigit():
                lines.append(f"  {key} = {{{value}}},")
            else:
                lines.append(f"  {key} = {{{value}}},")
        lines.append("}")
        return "\n".join(lines)

    def matches(self, keyword: str) -> bool:
        """Check if *keyword* appears in title, abstract, or keywords fields."""
        kw = keyword.lower()
        for field in ("title", "abstract", "keywords", "author"):
            if kw in self.get(field).lower():
                return True
        return kw in self.cite_key.lower()


# ---------------------------------------------------------------------------
# BibTeX parser
# ---------------------------------------------------------------------------

# Regex for entry start: @type{key,
_ENTRY_RE = re.compile(
    r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE
)

# Regex for field = {value} or field = "value" or field = number
_FIELD_RE = re.compile(
    r"(\w+)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d+))",
    re.DOTALL,
)


def parse_bib_file(filepath: str) -> List[BibEntry]:
    """
    Parse a .bib file and return a list of BibEntry objects.

    Handles nested braces one level deep and common formatting variations.
    """
    path = Path(filepath)
    if not path.exists():
        print(f"WARNING: File not found: {filepath}")
        return []

    text = path.read_text(encoding="utf-8", errors="replace")
    return parse_bib_string(text)


def parse_bib_string(text: str) -> List[BibEntry]:
    """Parse a BibTeX string into a list of BibEntry objects."""
    entries: List[BibEntry] = []

    # Split into raw entry blocks
    # Find all @type{ positions
    positions = [m.start() for m in _ENTRY_RE.finditer(text)]
    for idx, pos in enumerate(positions):
        end = positions[idx + 1] if idx + 1 < len(positions) else len(text)
        block = text[pos:end]

        m = _ENTRY_RE.match(block)
        if not m:
            continue

        entry_type = m.group(1)
        cite_key = m.group(2)

        # Skip preamble / string / comment
        if entry_type.lower() in ("preamble", "string", "comment"):
            continue

        fields = OrderedDict()
        for fm in _FIELD_RE.finditer(block[m.end():]):
            fname = fm.group(1).lower()
            fvalue = fm.group(2) or fm.group(3) or fm.group(4) or ""
            fields[fname] = fvalue.strip()

        entries.append(BibEntry(entry_type, cite_key, fields))

    return entries


def write_bib_file(entries: List[BibEntry], filepath: str) -> None:
    """Write a list of BibEntry objects to a .bib file."""
    with open(filepath, "w", encoding="utf-8") as fh:
        for entry in entries:
            fh.write(entry.to_bibtex())
            fh.write("\n\n")
    print(f"Wrote {len(entries)} entries to {filepath}")


# ---------------------------------------------------------------------------
# DOI metadata fetching
# ---------------------------------------------------------------------------

def fetch_bibtex_from_doi(doi: str) -> Optional[str]:
    """Fetch BibTeX from DOI via content negotiation (doi.org)."""
    url = f"https://doi.org/{doi}"
    headers = {"Accept": "application/x-bibtex"}
    try:
        resp = requests.get(url, headers=headers, timeout=20, allow_redirects=True)
        resp.raise_for_status()
        return resp.text.strip()
    except requests.exceptions.RequestException as exc:
        print(f"  [warning] DOI content negotiation failed: {exc}")
        return None


def fetch_metadata_from_crossref(doi: str) -> Optional[Dict[str, Any]]:
    """Fetch metadata from CrossRef API for a given DOI."""
    url = f"https://api.crossref.org/works/{doi}"
    headers = {"User-Agent": "LabMate-BibTeX/1.0 (mailto:labmate@example.com)"}
    try:
        resp = requests.get(url, headers=headers, timeout=20)
        resp.raise_for_status()
        return resp.json().get("message", {})
    except requests.exceptions.RequestException as exc:
        print(f"  [warning] CrossRef API failed: {exc}")
        return None


def add_entry_from_doi(doi: str) -> Optional[BibEntry]:
    """
    Fetch BibTeX for a DOI and parse it into a BibEntry.

    Tries content negotiation first; falls back to constructing from CrossRef metadata.
    """
    print(f"Fetching metadata for DOI: {doi}")

    # Method 1: Direct BibTeX via content negotiation
    bib_text = fetch_bibtex_from_doi(doi)
    if bib_text:
        entries = parse_bib_string(bib_text)
        if entries:
            print(f"  ✓ Got entry: {entries[0].cite_key}")
            return entries[0]

    # Method 2: Build from CrossRef metadata
    meta = fetch_metadata_from_crossref(doi)
    if not meta:
        print("  ✗ Could not retrieve metadata.")
        return None

    # Build authors string
    authors_raw = meta.get("author", [])
    authors = []
    for a in authors_raw:
        given = a.get("given", "")
        family = a.get("family", "")
        authors.append(f"{family}, {given}")
    author_str = " and ".join(authors)

    # Parse year
    pub_date = meta.get("published-print") or meta.get("published-online") or {}
    year = ""
    if pub_date.get("date-parts"):
        parts = pub_date["date-parts"][0]
        if parts:
            year = str(parts[0])

    title_list = meta.get("title", [])
    title = title_list[0] if title_list else ""

    container = meta.get("container-title", [])
    journal = container[0] if container else ""

    # Generate cite key: first_author_year
    first_family = authors_raw[0].get("family", "unknown") if authors_raw else "unknown"
    cite_key = re.sub(r"[^a-zA-Z]", "", first_family).lower() + year

    fields = OrderedDict()
    fields["author"] = author_str
    fields["title"] = title
    fields["journal"] = journal
    fields["year"] = year
    fields["doi"] = doi
    if meta.get("volume"):
        fields["volume"] = str(meta["volume"])
    if meta.get("page"):
        fields["pages"] = meta["page"]
    if meta.get("ISSN"):
        issns = meta["ISSN"]
        if issns:
            fields["issn"] = issns[0]

    entry = BibEntry("article", cite_key, fields)
    print(f"  ✓ Built entry: {cite_key}")
    return entry


# ---------------------------------------------------------------------------
# Search and filter
# ---------------------------------------------------------------------------

def search_entries(entries: List[BibEntry], keyword: str) -> List[BibEntry]:
    """Return entries matching *keyword* in title, abstract, keywords, or cite key."""
    return [e for e in entries if e.matches(keyword)]


def filter_by_author(entries: List[BibEntry], author: str) -> List[BibEntry]:
    """Return entries where *author* appears in the author field."""
    author_lower = author.lower()
    return [e for e in entries if author_lower in e.get("author").lower()]


def filter_by_year(entries: List[BibEntry], year_min: int = 0,
                   year_max: int = 9999) -> List[BibEntry]:
    """Return entries within the year range [year_min, year_max]."""
    results = []
    for e in entries:
        y = e.get("year")
        if y and y.isdigit():
            if year_min <= int(y) <= year_max:
                results.append(e)
    return results


# ---------------------------------------------------------------------------
# Merge bib files
# ---------------------------------------------------------------------------

def merge_bib_files(filepaths: List[str]) -> List[BibEntry]:
    """
    Merge multiple .bib files, removing duplicates by DOI or cite_key.
    """
    all_entries: List[BibEntry] = []
    seen_keys = set()
    seen_dois = set()

    for fp in filepaths:
        entries = parse_bib_file(fp)
        print(f"  {fp}: {len(entries)} entries")
        for entry in entries:
            doi = entry.get("doi").lower().strip()
            key = entry.cite_key.lower().strip()

            # Skip duplicates
            if doi and doi in seen_dois:
                continue
            if key in seen_keys:
                continue

            all_entries.append(entry)
            seen_keys.add(key)
            if doi:
                seen_dois.add(doi)

    print(f"  Merged total: {len(all_entries)} unique entries")
    return all_entries


# ---------------------------------------------------------------------------
# Validate
# ---------------------------------------------------------------------------

REQUIRED_FIELDS = {
    "article": ["author", "title", "journal", "year"],
    "inproceedings": ["author", "title", "booktitle", "year"],
    "book": ["author", "title", "publisher", "year"],
    "incollection": ["author", "title", "booktitle", "publisher", "year"],
    "phdthesis": ["author", "title", "school", "year"],
    "mastersthesis": ["author", "title", "school", "year"],
    "techreport": ["author", "title", "institution", "year"],
    "misc": ["title"],
}


def validate_entries(entries: List[BibEntry]) -> str:
    """Validate BibTeX entries and report issues."""
    lines: List[str] = ["=" * 70, "BibTeX Validation Report", "=" * 70]
    issues = 0

    for entry in entries:
        entry_issues: List[str] = []

        # Check required fields
        required = REQUIRED_FIELDS.get(entry.entry_type, ["author", "title", "year"])
        for field in required:
            if not entry.get(field).strip():
                entry_issues.append(f"Missing required field: {field}")

        # Check cite key
        if not entry.cite_key.strip():
            entry_issues.append("Empty cite key")

        # Check year is numeric
        year = entry.get("year")
        if year and not year.strip().isdigit():
            entry_issues.append(f"Non-numeric year: '{year}'")

        if entry_issues:
            issues += len(entry_issues)
            lines.append(f"\n  [{entry.cite_key}] ({entry.entry_type}):")
            for issue in entry_issues:
                lines.append(f"    ⚠ {issue}")

    if issues == 0:
        lines.append("\n  ✓ All entries are valid.")
    else:
        lines.append(f"\n  Total issues found: {issues}")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Export formatted references
# ---------------------------------------------------------------------------

def _format_apa(entry: BibEntry) -> str:
    """Format a single entry in APA 7th edition style."""
    authors_raw = entry.get("author")
    year = entry.get("year", "n.d.")
    title = entry.get("title", "")
    journal = entry.get("journal", "")
    volume = entry.get("volume", "")
    pages = entry.get("pages", "")
    doi = entry.get("doi", "")

    # Parse authors for APA format: Last, F. I., & Last, F. I.
    author_parts = [a.strip() for a in authors_raw.split(" and ")]
    apa_authors = []
    for ap in author_parts:
        if "," in ap:
            parts = ap.split(",", 1)
            family = parts[0].strip()
            given = parts[1].strip()
            initials = ". ".join([w[0] for w in given.split() if w]) + "."
            apa_authors.append(f"{family}, {initials}")
        else:
            apa_authors.append(ap)

    if len(apa_authors) > 20:
        author_str = ", ".join(apa_authors[:19]) + ", … " + apa_authors[-1]
    elif len(apa_authors) > 1:
        author_str = ", ".join(apa_authors[:-1]) + ", & " + apa_authors[-1]
    else:
        author_str = apa_authors[0] if apa_authors else "Unknown"

    ref = f"{author_str} ({year}). {title}."
    if journal:
        ref += f" *{journal}*"
        if volume:
            ref += f", *{volume}*"
        if pages:
            ref += f", {pages}"
        ref += "."
    if doi:
        ref += f" https://doi.org/{doi}"

    return ref


def _format_gbt7714(entry: BibEntry) -> str:
    """Format a single entry in GB/T 7714-2015 style (Chinese national standard)."""
    authors_raw = entry.get("author")
    year = entry.get("year", "")
    title = entry.get("title", "")
    journal = entry.get("journal", "")
    volume = entry.get("volume", "")
    pages = entry.get("pages", "")
    doi = entry.get("doi", "")

    # GB/T 7714 author format: 姓 名 or Last Given (up to 3, then 等/et al.)
    author_parts = [a.strip() for a in authors_raw.split(" and ")]
    if len(author_parts) > 3:
        gb_authors = ", ".join(author_parts[:3]) + ", et al"
    else:
        gb_authors = ", ".join(author_parts)

    # Determine document type marker
    doc_type = "[J]" if entry.entry_type in ("article",) else "[M]"

    ref = f"{gb_authors}. {title}{doc_type}. {journal}"
    if year:
        ref += f", {year}"
    if volume:
        ref += f", {volume}"
    if pages:
        ref += f": {pages}"
    ref += "."
    if doi:
        ref += f" DOI: {doi}."

    return ref


def export_references(entries: List[BibEntry], style: str = "apa") -> str:
    """Export all entries as a formatted reference list."""
    # Sort by author then year
    def sort_key(e):
        return (e.get("author", "zzz").lower(), e.get("year", "9999"))

    sorted_entries = sorted(entries, key=sort_key)

    lines: List[str] = []
    for idx, entry in enumerate(sorted_entries, 1):
        if style == "gbt7714":
            ref = _format_gbt7714(entry)
        else:
            ref = _format_apa(entry)
        lines.append(f"[{idx}] {ref}")

    return "\n\n".join(lines)


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_entries(entries: List[BibEntry], verbose: bool = False) -> None:
    """Print entries in a compact table."""
    if not entries:
        print("No entries found.")
        return

    print(f"\n{'#':<4} {'Key':<25} {'Year':<6} {'Author (first)':<25} {'Title':<50}")
    print("-" * 112)
    for idx, e in enumerate(entries, 1):
        first_author = e.get("author").split(" and ")[0].split(",")[0][:24]
        title = textwrap.shorten(e.get("title", "N/A"), width=48, placeholder="…")
        year = e.get("year", "?")
        print(f"{idx:<4} {e.cite_key:<25} {year:<6} {first_author:<25} {title:<50}")

        if verbose:
            print(f"     Journal: {e.get('journal', 'N/A')}")
            if e.get("doi"):
                print(f"     DOI: {e.get('doi')}")
            print()

    print(f"\nTotal: {len(entries)} entries")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="BibTeX reference manager for garden waste treatment research.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              python bibtex_manager.py --add-doi "10.1016/j.biortech.2023.128889" --bibfile refs.bib
              python bibtex_manager.py --search "composting" --bibfile refs.bib
              python bibtex_manager.py --filter-author "Wang" --filter-year 2020-2024 --bibfile refs.bib
              python bibtex_manager.py --merge a.bib b.bib c.bib --output merged.bib
              python bibtex_manager.py --validate --bibfile refs.bib
              python bibtex_manager.py --export apa --bibfile refs.bib --output references.txt
        """),
    )
    # Input
    parser.add_argument("--bibfile", "-b", help="Main .bib file to read/modify")

    # Add entries
    parser.add_argument("--add-doi", metavar="DOI",
                        help="Add entry by fetching metadata for this DOI")
    parser.add_argument("--add-manual", nargs=4,
                        metavar=("KEY", "AUTHOR", "TITLE", "YEAR"),
                        help="Add entry manually: cite_key author title year")

    # Search / filter
    parser.add_argument("--search", metavar="KEYWORD",
                        help="Search entries by keyword (title/abstract/author)")
    parser.add_argument("--filter-author", metavar="NAME",
                        help="Filter entries by author name")
    parser.add_argument("--filter-year", metavar="RANGE",
                        help="Filter by year range, e.g. '2020-2024' or '2023'")

    # Merge
    parser.add_argument("--merge", nargs="+", metavar="FILE",
                        help="Merge multiple .bib files")

    # Validate
    parser.add_argument("--validate", action="store_true",
                        help="Validate BibTeX syntax of all entries")

    # Export
    parser.add_argument("--export", choices=["apa", "gbt7714"],
                        help="Export formatted reference list")

    # Output
    parser.add_argument("--output", "-o", metavar="FILE",
                        help="Output file path (for merge, export, etc.)")

    # Display
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="Show detailed entry information")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    # Load existing entries
    entries: List[BibEntry] = []
    if args.bibfile:
        bib_path = Path(args.bibfile)
        if bib_path.exists():
            entries = parse_bib_file(args.bibfile)
            print(f"Loaded {len(entries)} entries from {args.bibfile}")
        else:
            print(f"Bib file not found — will create: {args.bibfile}")

    # --- Add from DOI ---
    if args.add_doi:
        new_entry = add_entry_from_doi(args.add_doi)
        if new_entry:
            # Check for duplicate
            existing_dois = {e.get("doi").lower() for e in entries if e.get("doi")}
            if new_entry.get("doi").lower() in existing_dois:
                print(f"  ⚠ Entry with this DOI already exists. Skipping.")
            else:
                entries.append(new_entry)
                print(new_entry.to_bibtex())
                if args.bibfile:
                    write_bib_file(entries, args.bibfile)

    # --- Add manually ---
    if args.add_manual:
        key, author, title, year = args.add_manual
        fields = OrderedDict()
        fields["author"] = author
        fields["title"] = title
        fields["year"] = year
        new_entry = BibEntry("article", key, fields)
        entries.append(new_entry)
        print(f"Added manual entry: {key}")
        print(new_entry.to_bibtex())
        if args.bibfile:
            write_bib_file(entries, args.bibfile)

    # --- Search ---
    if args.search:
        results = search_entries(entries, args.search)
        print(f"\nSearch results for '{args.search}':")
        print_entries(results, verbose=args.verbose)

    # --- Filter by author ---
    if args.filter_author:
        results = filter_by_author(entries, args.filter_author)
        print(f"\nEntries by author '{args.filter_author}':")
        print_entries(results, verbose=args.verbose)

    # --- Filter by year ---
    if args.filter_year:
        yr = args.filter_year
        if "-" in yr:
            parts = yr.split("-")
            y_min, y_max = int(parts[0]), int(parts[1])
        else:
            y_min = y_max = int(yr)
        results = filter_by_year(entries, y_min, y_max)
        print(f"\nEntries from {y_min}–{y_max}:")
        print_entries(results, verbose=args.verbose)

    # --- Merge ---
    if args.merge:
        print(f"\nMerging {len(args.merge)} files:")
        merged = merge_bib_files(args.merge)
        out = args.output or "merged.bib"
        write_bib_file(merged, out)

    # --- Validate ---
    if args.validate:
        validate_entries(entries)

    # --- Export ---
    if args.export:
        ref_text = export_references(entries, style=args.export)
        print(f"\n--- Formatted References ({args.export.upper()}) ---\n")
        print(ref_text)
        if args.output:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(ref_text + "\n")
            print(f"\nExported to {args.output}")

    # If nothing specific was requested, just list entries
    if not any([args.add_doi, args.add_manual, args.search, args.filter_author,
                args.filter_year, args.merge, args.validate, args.export]):
        if entries:
            print_entries(entries, verbose=args.verbose)
        else:
            parser.print_help()


if __name__ == "__main__":
    main()
