#!/usr/bin/env python3
"""Measure explicit paper records and build/search a local material index.

Uses only the standard library. It does not infer paragraphs from PDF lines or
Markdown, perform semantic/vector search, edit records, or download papers.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from typing import Any


KINDS = {"structure", "logic", "language", "figure", "table", "citation", "layout"}
VENUE_TYPES = {"journal", "conference", "preprint", "thesis"}
UNIT_DEFINITION = (
    "Mixed counting unit: each Chinese character counts as 1; each continuous Latin-script word "
    "(such as English or Dutch) counts as 1 (an internal hyphen or apostrophe does not split it); "
    "each separate number (decimals included) counts as 1; punctuation, white space and formula symbols do not count. "
    "This is not the official word count method of any venue; paragraphs are not inferred from PDF line breaks or Markdown."
)
_LETTERS = r"A-Za-z\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u02af"
_TOKEN = re.compile(
    rf"[{_LETTERS}][{_LETTERS}0-9]*(?:['’\-][{_LETTERS}0-9]+)*"
    r"|[0-9]+(?:[.,][0-9]+)*"
    r"|[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\U00020000-\U0002fa1f\U00030000-\U000323af]"
)


def word_units(text: str) -> int:
    return len(_TOKEN.findall(text))


def issue(code: str, path: str, message: str, record: str | None = None) -> dict:
    result = {"code": code, "path": path, "message": message}
    if record:
        result["record"] = record
    return result


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def source_path(value: str, record_path: Path) -> Path:
    if "\0" in value:
        raise ValueError("The path must not contain a NUL character")
    path = Path(value).expanduser()
    return (path if path.is_absolute() else record_path.parent / path).resolve()


def protected_paths(record: Any, record_path: Path) -> set[Path]:
    """Collect source paths even when other fields make the record invalid."""
    paths = {record_path.resolve()}
    # Publication pages and other originals can exist without a schema field.
    # Protect only existing files in the paper's documented source directory.
    source_directory = record_path.parent / "source"
    if source_directory.is_dir():
        paths.update(path.resolve() for path in source_directory.rglob("*") if path.is_file())
    if not isinstance(record, dict):
        return paths
    source = record.get("source", {})
    if isinstance(source, dict):
        for field in ("text_path", "pdf_path"):
            value = source.get(field)
            if isinstance(value, str) and value.strip():
                try:
                    paths.add(source_path(value, record_path))
                except (OSError, ValueError):
                    pass  # Validation reports malformed paths; never use them for output.
    materials = record.get("materials", [])
    if isinstance(materials, list):
        for material in materials:
            if isinstance(material, dict) and isinstance(material.get("source"), dict):
                asset = material["source"].get("asset")
                if isinstance(asset, str) and asset.strip():
                    try:
                        paths.add(source_path(asset, record_path))
                    except (OSError, ValueError):
                        pass
    return paths


def validate_record(record: Any, record_path: Path) -> tuple[list[dict], list[dict]]:
    errors: list[dict] = []
    warnings: list[dict] = []
    record_name = str(record_path.resolve())

    def error(code: str, path: str, message: str) -> None:
        errors.append(issue(code, path, message, record_name))

    def warn(code: str, path: str, message: str) -> None:
        warnings.append(issue(code, path, message, record_name))

    def string(value: Any, path: str, required: bool = False) -> bool:
        if value is None and not required:
            return True
        if not isinstance(value, str) or (required and not value.strip()):
            error("type", path, "Must be a non-empty string" if required else "Must be a string or null")
            return False
        return True

    def strings(value: Any, path: str) -> bool:
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            error("type", path, "Must be an array of strings")
            return False
        return True

    def page(value: Any, path: str) -> None:
        if value is not None and (type(value) is not int or value < 1):
            error("page", path, "The PDF page number must be an integer starting at 1, or null")

    if not isinstance(record, dict):
        error("type", "$", "The record must be a JSON object")
        return errors, warnings
    paper = record.get("paper")
    source = record.get("source")
    sections = record.get("sections")
    materials = record.get("materials")
    if not isinstance(paper, dict):
        error("type", "paper", "Must be an object")
    else:
        for field in ("id", "title"):
            string(paper.get(field), f"paper.{field}", required=True)
        for field in ("venue", "article_type", "doi", "url", "version", "selection_reason"):
            string(paper.get(field), f"paper.{field}")
        for field in ("authors", "directions"):
            strings(paper.get(field, []), f"paper.{field}")
        year = paper.get("year")
        if type(year) is not int or not 1 <= year <= 9999:
            error("year", "paper.year", "Must be an integer year from 1 to 9999")
        if not isinstance(paper.get("venue_type"), str) or paper["venue_type"] not in VENUE_TYPES:
            error("venue_type", "paper.venue_type", "Must be journal/conference/preprint/thesis")
    if not isinstance(source, dict):
        error("type", "source", "Must be an object")
    else:
        if not isinstance(source.get("coverage"), str) or source["coverage"] not in {"complete", "partial"}:
            error("coverage", "source.coverage", "Must be complete or partial")
        elif source["coverage"] == "partial":
            warn("partial_source", "source.coverage", "Full-text coverage is incomplete; the deconstruction report must not be marked as complete")
        strings(source.get("notes", []), "source.notes")
        for field in ("text_path", "pdf_path"):
            value = source.get(field)
            if string(value, f"source.{field}") and value:
                try:
                    resolved = source_path(value, record_path)
                    if not resolved.is_file():
                        warn("missing_asset", f"source.{field}", f"The source file does not exist or is not a file: {resolved}")
                except (OSError, ValueError) as exc:
                    error("asset_path", f"source.{field}", f"Invalid source path: {exc}")
    if not isinstance(sections, list):
        error("type", "sections", "Must be an array")
        sections = []
    if not isinstance(materials, list):
        error("type", "materials", "Must be an array")
        materials = []

    section_ids: set[str] = set()
    paragraph_ids: set[str] = set()
    parents: dict[str, str | None] = {}
    relations: list[tuple[str, Any]] = []
    for i, section in enumerate(sections):
        prefix = f"sections[{i}]"
        if not isinstance(section, dict):
            error("type", prefix, "Must be an object")
            continue
        sid = section.get("id")
        if string(sid, prefix + ".id", required=True):
            if sid in section_ids:
                error("duplicate_id", prefix + ".id", f"Duplicate section id: {sid}")
            section_ids.add(sid)
        string(section.get("title"), prefix + ".title", required=True)
        parent = section.get("parent_id")
        if string(parent, prefix + ".parent_id") and isinstance(sid, str):
            parents[sid] = parent
        if type(section.get("in_main_body")) is not bool:
            error("type", prefix + ".in_main_body", "Must be set explicitly to true or false")
        paragraphs = section.get("paragraphs")
        if not isinstance(paragraphs, list):
            error("type", prefix + ".paragraphs", "Must be an array")
            continue
        for j, paragraph in enumerate(paragraphs):
            pp = f"{prefix}.paragraphs[{j}]"
            if not isinstance(paragraph, dict):
                error("type", pp, "Must be an object")
                continue
            pid = paragraph.get("id")
            if string(pid, pp + ".id", required=True):
                if pid in paragraph_ids:
                    error("duplicate_id", pp + ".id", f"Duplicate paragraph id: {pid}")
                paragraph_ids.add(pid)
            string(paragraph.get("text"), pp + ".text", required=True)
            page(paragraph.get("page"), pp + ".page")
            printed_page = paragraph.get("printed_page")
            if printed_page is not None and not isinstance(printed_page, (str, int)):
                error("type", pp + ".printed_page", "Must be a string, an integer or null")
            if type(printed_page) is bool:
                error("type", pp + ".printed_page", "A boolean is not a page number")
            for field in ("location", "main_function", "omission_loss", "evidence", "interpretation", "reuse"):
                string(paragraph.get(field), f"{pp}.{field}")
            for field in ("supporting_functions", "conditions"):
                strings(paragraph.get(field, []), f"{pp}.{field}")
            if type(paragraph.get("count_in_body")) is not bool:
                error("type", pp + ".count_in_body", "Must be set explicitly to true or false")
            gaps = [field for field in ("main_function", "omission_loss")
                    if not isinstance(paragraph.get(field), str) or not paragraph[field].strip()]
            if gaps and section.get("in_main_body") is True and paragraph.get("count_in_body") is True:
                warn("annotation_gap", pp, f"Paragraph {pid} has no annotation for: {', '.join(gaps)}")
            rows = paragraph.get("relations", [])
            if not isinstance(rows, list):
                error("type", pp + ".relations", "Must be an array")
            else:
                for k, relation in enumerate(rows):
                    rp = f"{pp}.relations[{k}]"
                    if not isinstance(relation, dict):
                        error("type", rp, "Must be an object")
                        continue
                    string(relation.get("to"), rp + ".to", required=True)
                    string(relation.get("type"), rp + ".type", required=True)
                    string(relation.get("explanation"), rp + ".explanation")
                    relations.append((rp + ".to", relation.get("to")))
    for sid, parent in parents.items():
        if parent is not None and parent not in section_ids:
            error("missing_parent", f"section:{sid}.parent_id", f"The parent section does not exist: {parent}")
    for sid in parents:
        seen: set[str] = set()
        cursor: str | None = sid
        while cursor in parents:
            if cursor in seen:
                error("parent_cycle", f"section:{sid}.parent_id", f"The parent sections form a cycle (involving {cursor})")
                break
            seen.add(cursor)
            cursor = parents[cursor]
    for path, target in relations:
        if isinstance(target, str) and target not in paragraph_ids:
            error("missing_paragraph", path, f"The relation points to a paragraph that does not exist: {target}")

    material_ids: set[str] = set()
    for i, material in enumerate(materials):
        prefix = f"materials[{i}]"
        if not isinstance(material, dict):
            error("type", prefix, "Must be an object")
            continue
        mid = material.get("id")
        if string(mid, prefix + ".id", required=True):
            if mid in material_ids:
                error("duplicate_id", prefix + ".id", f"Duplicate asset id: {mid}")
            material_ids.add(mid)
        if not isinstance(material.get("kind"), str) or material["kind"] not in KINDS:
            error("kind", prefix + ".kind", "Invalid asset kind")
        for field in ("function", "observed", "reusable"):
            string(material.get(field), f"{prefix}.{field}")
        strings(material.get("conditions", []), prefix + ".conditions")
        if not isinstance(material.get("basis"), str) or material["basis"] not in {"observed", "inferred"}:
            error("basis", prefix + ".basis", "Must be observed or inferred")
        sid = material.get("section_id")
        if string(sid, prefix + ".section_id") and sid is not None and sid not in section_ids:
            error("missing_section", prefix + ".section_id", f"The section does not exist: {sid}")
        pids = material.get("paragraph_ids", [])
        if strings(pids, prefix + ".paragraph_ids"):
            for pid in pids:
                if pid not in paragraph_ids:
                    error("missing_paragraph", prefix + ".paragraph_ids", f"The paragraph does not exist: {pid}")
        msource = material.get("source")
        if not isinstance(msource, dict):
            error("type", prefix + ".source", "Must be an object")
            continue
        page(msource.get("page"), prefix + ".source.page")
        for field in ("location", "figure_number", "asset", "url", "excerpt"):
            string(msource.get(field), f"{prefix}.source.{field}")
        asset = msource.get("asset")
        if isinstance(asset, str) and asset:
            try:
                resolved = source_path(asset, record_path)
                if not resolved.is_file():
                    warn("missing_asset", prefix + ".source.asset", f"The asset's file does not exist or is not a file: {resolved}")
            except (OSError, ValueError) as exc:
                error("asset_path", prefix + ".source.asset", f"Invalid path to the file of the asset: {exc}")
        elif isinstance(material.get("kind"), str) and material["kind"] in {"table", "figure"}:
            warn("missing_asset", prefix + ".source.asset", "The file of the original figure/table has not been kept yet for this figure/table asset")
    requirements = record.get("venue_requirements", {})
    if not isinstance(requirements, dict):
        error("type", "venue_requirements", "Must be an object")
    else:
        for field in ("checked_on", "url"):
            string(requirements.get(field), f"venue_requirements.{field}")
        strings(requirements.get("notes", []), "venue_requirements.notes")
    return errors, warnings


def measure_record(record: dict, record_path: Path) -> dict:
    errors, warnings = validate_record(record, record_path)
    base = {"record_path": str(record_path.resolve()), "unit_definition": UNIT_DEFINITION,
            "errors": errors, "warnings": warnings}
    if errors:
        return {"status": "invalid", **base}
    sections = record["sections"]
    total_words = sum(word_units(p["text"]) for s in sections if s["in_main_body"]
                      for p in s["paragraphs"] if p["count_in_body"])
    total_paragraphs = sum(1 for s in sections if s["in_main_body"]
                           for p in s["paragraphs"] if p["count_in_body"])
    if total_words == 0:
        warnings.append(issue("empty_body", "sections", "The main text count used as the denominator is 0; ratios are returned as null", str(record_path.resolve())))
    children: dict[str, list[str]] = {s["id"]: [] for s in sections}
    direct: dict[str, dict] = {}
    excluded_sections = []
    excluded_paragraphs = []
    gaps = []
    for section in sections:
        sid = section["id"]
        if section.get("parent_id") is not None:
            children[section["parent_id"]].append(sid)
        paragraphs = section["paragraphs"]
        counted = [p for p in paragraphs if section["in_main_body"] and p["count_in_body"]]
        direct[sid] = {
            "paragraph_count": len(paragraphs), "word_units": sum(word_units(p["text"]) for p in paragraphs),
            "body_paragraph_count": len(counted), "body_word_units": sum(word_units(p["text"]) for p in counted),
        }
        if not section["in_main_body"]:
            excluded_sections.append({"id": sid, "title": section["title"], **direct[sid]})
        for paragraph in paragraphs:
            if section["in_main_body"] and not paragraph["count_in_body"]:
                excluded_paragraphs.append({"section_id": sid, "id": paragraph["id"],
                                            "word_units": word_units(paragraph["text"]),
                                            "location": paragraph.get("location")})
            missing = [key for key in ("main_function", "omission_loss")
                       if not isinstance(paragraph.get(key), str) or not paragraph[key].strip()]
            if missing and section["in_main_body"] and paragraph["count_in_body"]:
                gaps.append({"section_id": sid, "paragraph_id": paragraph["id"], "missing": missing})
    subtree: dict[str, dict] = {}

    def aggregate(sid: str) -> dict:
        if sid not in subtree:
            counts = Counter(direct[sid])
            for child in children[sid]:
                counts.update(aggregate(child))
            subtree[sid] = dict(counts)
        return subtree[sid]

    rows = []
    for section in sections:
        sid = section["id"]
        aggregate(sid)
        d = dict(direct[sid])
        sub = dict(subtree[sid])
        for counts in (d, sub):
            counts["body_ratio"] = counts["body_word_units"] / total_words if total_words else None
        rows.append({"id": sid, "title": section["title"], "parent_id": section.get("parent_id"),
                     "in_main_body": section["in_main_body"], "direct": d, "subtree": sub})
    return {"status": "partial" if warnings else "complete", **base,
            "status_scope": "Shows only whether gaps were reported in the statistics and fields of the record; it does not mean that the four-layer deconstruction is complete. source_coverage shows only how much of the full text was obtained.",
            "paper_id": record["paper"]["id"], "source_coverage": record["source"]["coverage"],
            "body": {"paragraph_count": total_paragraphs, "word_units": total_words},
            "ratio_note": "The denominator of body_ratio is only the mixed counting units of the main text; direct ratios can be added up, but the subtree ratios of parent sections overlap and cannot be added up.",
            "sections": rows, "excluded_sections": excluded_sections,
            "excluded_paragraphs": excluded_paragraphs, "annotation_gaps": gaps}


def build_index(library: Path) -> tuple[dict, set[Path]]:
    papers: list[dict] = []
    materials: list[dict] = []
    errors: list[dict] = []
    warnings: list[dict] = []
    protected: set[Path] = set()
    paper_ids: set[str] = set()
    root = library.resolve()
    paper_dir = root / "papers"
    if not paper_dir.is_dir():
        errors.append(issue("missing_library", str(paper_dir), "The asset library must contain a papers directory"))
    record_paths = sorted(paper_dir.glob("*/record.json")) if paper_dir.is_dir() else []
    if paper_dir.is_dir() and not record_paths:
        warnings.append(issue("empty_library", str(paper_dir), "No papers/*/record.json found"))
    for path in record_paths:
        # A malformed record must not leave the originals beside it unprotected.
        protected.update(protected_paths(None, path))
        try:
            record = read_json(path)
        except (OSError, ValueError) as exc:
            errors.append(issue("read_error", "$", str(exc), str(path.resolve())))
            continue
        protected.update(protected_paths(record, path))
        record_errors, record_warnings = validate_record(record, path)
        errors.extend(record_errors)
        warnings.extend(record_warnings)
        if record_errors:
            continue
        paper = record["paper"]
        if paper["id"] in paper_ids:
            errors.append(issue("duplicate_paper_id", "paper.id", f"Duplicate paper id in the library: {paper['id']}", str(path.resolve())))
            continue
        paper_ids.add(paper["id"])
        summary = dict(paper)
        summary.update({"record_path": str(path.resolve()), "source_coverage": record["source"]["coverage"],
                        "material_count": len(record["materials"]),
                        "record_status": "partial" if record_warnings else "complete"})
        papers.append(summary)
        section_titles = {s["id"]: s["title"] for s in record["sections"]}
        for material in record["materials"]:
            entry = dict(material)
            entry["source"] = dict(material["source"])
            if entry["source"].get("asset"):
                entry["source"]["asset"] = str(source_path(entry["source"]["asset"], path))
            entry.update({"paper_id": paper["id"], "paper_title": paper["title"],
                          "year": paper["year"], "venue": paper.get("venue"),
                          "venue_type": paper["venue_type"], "article_type": paper.get("article_type"),
                          "directions": paper.get("directions", []),
                          "section_title": section_titles.get(material.get("section_id")),
                          "record_path": str(path.resolve()),
                          "source_coverage": record["source"]["coverage"],
                          "record_status": summary["record_status"]})
            materials.append(entry)
    result = {"status": "partial" if errors or warnings else "complete", "library_path": str(root),
              "status_scope": "Shows only whether errors/gaps were reported for the scanned records; it does not mean that the four-layer analysis of the papers is complete. source_coverage shows only how much of the full text was obtained.",
              "records_found": len(record_paths), "papers_indexed": len(papers),
              "materials_indexed": len(materials), "errors": errors, "warnings": warnings,
              "papers": papers, "materials": materials}
    return result, protected


def search_index(index: dict, *, query: str = "", function: str | None = None,
                 section: str | None = None, venue_type: str | None = None, venue: str | None = None,
                 year_from: int | None = None, year_to: int | None = None,
                 direction: str | None = None, kind: str | None = None,
                 limit: int = 20) -> dict:
    if not isinstance(index, dict) or not isinstance(index.get("materials"), list):
        raise ValueError("The index must be an object generated by the index subcommand and contain a materials array")
    if not isinstance(index.get("papers", []), list):
        raise ValueError("papers in the index must be an array")
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    terms = query.casefold().split()
    results = []
    for row in index["materials"]:
        if not isinstance(row, dict):
            raise ValueError("materials in the index contains an invalid entry")
        if not isinstance(row.get("paper_id"), str) or not row["paper_id"]:
            raise ValueError("An entry of materials in the index has no paper_id")
        searchable = " ".join(str(row.get(field) or "") for field in
                              ("function", "paper_title", "section_title", "observed", "reusable"))
        conditions = row.get("conditions", [])
        if not isinstance(conditions, list):
            raise ValueError("conditions of an entry of materials in the index must be an array")
        searchable += " " + " ".join(str(value) for value in conditions)
        searchable = searchable.casefold()
        if not all(term in searchable for term in terms):
            continue
        if function and function.casefold() not in str(row.get("function") or "").casefold():
            continue
        if section and section.casefold() not in (str(row.get("section_id") or "") + " " + str(row.get("section_title") or "")).casefold():
            continue
        if venue_type and row.get("venue_type") != venue_type:
            continue
        if venue and venue.casefold() not in str(row.get("venue") or "").casefold():
            continue
        year = row.get("year")
        if (year_from is not None or year_to is not None) and type(year) is not int:
            raise ValueError("year of an entry of materials in the index must be an integer")
        if year_from is not None and year < year_from:
            continue
        if year_to is not None and year > year_to:
            continue
        if direction:
            directions = row.get("directions", [])
            if not isinstance(directions, list):
                raise ValueError("directions of an entry of materials in the index must be an array")
            if not any(direction.casefold() in str(value).casefold() for value in directions):
                continue
        if kind and row.get("kind") != kind:
            continue
        results.append(row)
    returned = results[:limit]
    matched_ids = {row["paper_id"] for row in returned}
    matched_papers = [paper for paper in index.get("papers", [])
                      if isinstance(paper, dict) and paper.get("id") in matched_ids]
    return {"status": index.get("status", "unknown"),
            "search_method": "Literal substring match after Unicode casefold; query is split on white space, and all words and filters must match; no vector/semantic search.",
            "matched_count": len(results), "returned_count": min(len(results), limit),
            "results": returned, "papers": matched_papers, "index_errors": index.get("errors", []),
            "index_warnings": index.get("warnings", [])}


def emit(result: dict, output: str | None = None, protected: set[Path] | None = None) -> bool:
    if output:
        path = Path(output).expanduser().resolve()
        same_file = path in (protected or set())
        if path.exists() and not same_file:
            for source in protected or set():
                try:
                    if source.exists() and path.samefile(source):
                        same_file = True
                        break
                except OSError:
                    continue
        if same_file:
            result = {"status": "invalid", "errors": [issue("protected_output", str(path),
                      "The output path must not overwrite a source record, a paper source or a figure/table file")], "warnings": []}
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return True


def positive_limit(value: str) -> int:
    result = int(value)
    if result < 1:
        raise argparse.ArgumentTypeError("limit must be greater than 0")
    return result


def cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Statistics for paper deconstruction records, a local asset index and literal search")
    commands = parser.add_subparsers(dest="command", required=True)
    measure = commands.add_parser("measure", help="Count the explicit sections/paragraphs without changing the source record")
    measure.add_argument("record")
    measure.add_argument("--output")
    index = commands.add_parser("index", help="Scan only LIBRARY/papers/*/record.json")
    index.add_argument("library")
    index.add_argument("--output")
    search = commands.add_parser("search", help="Search the asset rows in the index (all filters must match)")
    search.add_argument("index")
    search.add_argument("--query", default="")
    search.add_argument("--function")
    search.add_argument("--section")
    search.add_argument("--venue-type", choices=sorted(VENUE_TYPES))
    search.add_argument("--venue", help="Substring of the venue name, matched after casefold")
    search.add_argument("--year-from", type=int)
    search.add_argument("--year-to", type=int)
    search.add_argument("--direction")
    search.add_argument("--kind", choices=sorted(KINDS))
    search.add_argument("--limit", type=positive_limit, default=20)
    args = parser.parse_args(argv)
    try:
        if args.command == "measure":
            path = Path(args.record)
            record = read_json(path)
            result = measure_record(record, path)
            saved = emit(result, args.output, protected_paths(record, path))
        elif args.command == "index":
            result, protected = build_index(Path(args.library))
            saved = emit(result, args.output, protected)
        else:
            if any(value is not None and not 1 <= value <= 9999 for value in (args.year_from, args.year_to)):
                raise ValueError("Year filter values must be from 1 to 9999")
            if args.year_from is not None and args.year_to is not None and args.year_from > args.year_to:
                raise ValueError("year-from must not be later than year-to")
            result = search_index(read_json(Path(args.index)), query=args.query,
                                  function=args.function, section=args.section, venue_type=args.venue_type, venue=args.venue,
                                  year_from=args.year_from, year_to=args.year_to,
                                  direction=args.direction, kind=args.kind, limit=args.limit)
            saved = emit(result)
        return 0 if saved and not result.get("errors") else 2
    except (OSError, ValueError, TypeError) as exc:
        emit({"status": "invalid", "errors": [issue("operation_error", "$", str(exc))], "warnings": []})
        return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(cli())
