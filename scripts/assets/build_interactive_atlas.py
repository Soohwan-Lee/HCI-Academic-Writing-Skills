#!/usr/bin/env python3
"""Build the self-contained interactive corpus & structure atlas (docs/atlas.html).

Reads committed repository data:
- research/corpus.json (128 curated paper metadata rows)
- research/analyses/P*.md (128 full-text analytical notes)
- research/structure-maps/{spines,flows,intro-moves}.json
- research/measurements/{structure-spines,intro-moves,evidence-usage,nlp-analysis}.json

Outputs:
- docs/atlas.html (deterministic, zero external network dependencies, bilingual EN/KO,
  filterable across flows, section spines, introduction moves, and all 128 notes, plus a
  browser-side LaTeX outline comparator). Verify byte-identically with --check.

Pure Python 3.9+ stdlib.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
CORPUS_JSON = ROOT / "research" / "corpus.json"
ANALYSES_DIR = ROOT / "research" / "analyses"
MAPS_DIR = ROOT / "research" / "structure-maps"
MEAS_DIR = ROOT / "research" / "measurements"
OUT_HTML = ROOT / "docs" / "atlas.html"

sys.path.insert(0, str(ROOT / "scripts"))
import analyze_corpus_nlp as nlp  # noqa: E402


def extract_note_highlights(md_text: str) -> dict[str, object]:
    """Extract a concise architecture summary sentence and up to 4 transferable decisions."""
    arch_summary = ""
    m_arch = re.search(
        r"^##\s+(?:Architecture|Section|Overall|Structure|Rhetorical)[^\n]*\n+(.+?)(?=\n\n|\n##\s+|\Z)",
        md_text,
        flags=re.M | re.S | re.I,
    )
    if m_arch:
        first_para = re.sub(r"\s+", " ", m_arch.group(1)).strip()
        first_para = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", first_para)
        first_para = re.sub(r"[*_`]", "", first_para)
        sent = re.split(r"(?<=[.!?])\s+", first_para)[0]
        arch_summary = sent[:260]

    decisions: list[str] = []
    m_dec = re.search(
        r"^##\s+(?:Transferable|Reusable|Writing decisions|Actionable|Takeaways)[^\n]*\n+(.+?)(?=\n##\s+|\Z)",
        md_text,
        flags=re.M | re.S | re.I,
    )
    if m_dec:
        for line in m_dec.group(1).splitlines():
            s = line.strip()
            if s.startswith(("- ", "* ")):
                item = re.sub(r"^[-*]\s+", "", s)
                item = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", item)
                item = re.sub(r"[*_`]", "", item).strip()
                if item:
                    decisions.append(item[:220])
            if len(decisions) >= 4:
                break

    if not arch_summary:
        # Fallback: first non-heading body paragraph after H1/Source/Analysis status
        paras = [
            p.strip()
            for p in re.split(r"\n\s*\n", md_text)
            if p.strip()
            and not p.strip().startswith(("#", "**Source", "**Analysis", "Source:", "Analysis status:"))
        ]
        if paras:
            p0 = re.sub(r"\s+", " ", paras[0])
            p0 = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", p0)
            p0 = re.sub(r"[*_`]", "", p0)
            arch_summary = re.split(r"(?<=[.!?])\s+", p0)[0][:260]

    return {"arch": arch_summary, "decisions": decisions}


def build_payload() -> dict:
    corpus = json.loads(CORPUS_JSON.read_text(encoding="utf-8"))
    spines_raw = json.loads((MAPS_DIR / "spines.json").read_text(encoding="utf-8"))
    spines_meas = json.loads((MEAS_DIR / "structure-spines.json").read_text(encoding="utf-8"))
    flows_raw = json.loads((MAPS_DIR / "flows.json").read_text(encoding="utf-8"))
    intro_meas = json.loads((MEAS_DIR / "intro-moves.json").read_text(encoding="utf-8"))
    intro_raw = json.loads((MAPS_DIR / "intro-moves.json").read_text(encoding="utf-8"))
    usage = json.loads((MEAS_DIR / "evidence-usage.json").read_text(encoding="utf-8"))
    nlp_data = json.loads((MEAS_DIR / "nlp-analysis.json").read_text(encoding="utf-8"))

    # Map S-map -> P short id via S*.md source link
    map_files: dict[str, str] = {}
    s_to_p: dict[str, str] = {}
    p_to_s: dict[str, str] = {}
    for p in sorted(MAPS_DIR.glob("S[0-9][0-9]-*.md")):
        sid = p.name.split("-", 1)[0]
        map_files[sid] = f"../research/structure-maps/{p.name}"
        txt = p.read_text(encoding="utf-8")
        m = re.search(r"\.\./analyses/(P\d+)-", txt)
        if m:
            s_to_p[sid] = m.group(1)
            p_to_s[m.group(1)] = sid

    spines_by_id = {m["id"]: m for m in spines_raw["maps"]}
    spines_meas_by_id = {m["id"]: m for m in spines_meas["maps"]}
    flows_by_id = {m["id"]: m for m in flows_raw["maps"]}
    intro_by_short = {p["id"].split("-", 1)[0]: p for p in intro_meas["papers"]}
    usage_by_id = {p["id"]: p for p in usage["papers"]}
    profiles_by_id = {p["id"]: p for p in nlp_data["section_profiles_12"]["papers"]}

    motif_patterns = [(m["id"], re.compile(m["regex"], re.I)) for m in nlp.GUARDRAIL_MOTIFS]
    motif_meta = [{"id": m["id"], "label": m["label"]} for m in nlp.GUARDRAIL_MOTIFS]

    papers_out = []
    by_short_full: dict[str, dict] = {}
    for row in corpus:
        full_id = row["id"]
        short_id = full_id.split("-", 1)[0]
        by_short_full[short_id] = row
        note_path = ROOT / "research" / row["analysis"]
        raw_md = note_path.read_text(encoding="utf-8")
        cleaned = nlp.extract_rhetorical_body(raw_md)
        matched_motifs = [mid for mid, pat in motif_patterns if pat.search(cleaned)]
        hl = extract_note_highlights(raw_md)
        u_entry = usage_by_id.get(full_id, {})
        prof = profiles_by_id.get(full_id)
        im = intro_by_short.get(short_id)
        sid = p_to_s.get(short_id)

        papers_out.append({
            "id": full_id,
            "short_id": short_id,
            "title": row["title"],
            "authors": row["authors"],
            "venue": row["venue"],
            "year": row.get("presentation_year") or row["publication_year"],
            "doi": row.get("doi"),
            "route": row["primary_writing_route"],
            "knowledge_object": row["primary_knowledge_object"],
            "method": row["method"],
            "selection_reason": row["selection_reason"],
            "award_status": row["award"]["status"],
            "award_verified": row["award"]["status"] != "unverified",
            "note_href": f"../research/{row['analysis']}",
            "s_map": sid,
            "s_map_href": map_files.get(sid) if sid else None,
            "arch_summary": hl["arch"],
            "decisions": hl["decisions"],
            "cited_count": u_entry.get("skill_files_citing", 0),
            "cited_files": u_entry.get("files", []),
            "motifs": matched_motifs,
            "intro": {
                "raw": im["raw"],
                "collapsed": im["collapsed"],
                "group": im["group"],
                "source": im["source"],
            } if im else None,
            "profile": {
                "protocol": prof["protocol"],
                "tokens": prof["extracted_body_tokens"],
                "sections": prof["section_count"],
                "aggregated": prof["has_aggregated_sections"],
                "aggregation_note": prof["aggregation_note"],
                "shares": prof["role_shares_pct"],
            } if prof else None,
        })

    maps_out = []
    for sid in sorted(spines_by_id.keys()):
        sp = spines_by_id[sid]
        sm = spines_meas_by_id[sid]
        fl = flows_by_id[sid]
        pid = s_to_p[sid]
        prow = by_short_full[pid]
        maps_out.append({
            "id": sid,
            "short_paper_id": pid,
            "full_paper_id": prow["id"],
            "paper_label": fl.get("paper", sp["paper"]),
            "title": prow["title"],
            "venue": prow["venue"],
            "year": prow.get("presentation_year") or prow["publication_year"],
            "route": prow["primary_writing_route"],
            "family": sp["family"],
            "href": map_files[sid],
            "note_href": f"../research/{prow['analysis']}",
            "doi": prow.get("doi"),
            "sections": sp["sections"],
            "sequence": sm["sequence"],
            "collapsed_spine": sm["collapsed_spine"],
            "distance_to_OLMFDC": sm["distance_to_OLMFDC"],
            "nearest": sm["nearest"],
            "nearest_distance": sm["nearest_distance"],
            "flow_nodes": fl["nodes"],
        })

    return {
        "counts": {
            "papers": len(papers_out),
            "maps": len(maps_out),
            "intros": intro_meas["papers_coded"],
            "profiles": len(nlp_data["section_profiles_12"]["papers"]),
            "cited": usage["papers_cited"],
            "awards": sum(1 for p in papers_out if p["award_verified"]),
        },
        "roles": spines_raw["roles"],
        "moves": intro_raw["scheme"]["moves"],
        "motifs": motif_meta,
        "profile_roles": nlp_data["section_profiles_12"]["role_names"],
        "maps": maps_out,
        "papers": papers_out,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HCI Academic Writing Atlas — Flows, Spines, Introductions &amp; 128 Notes</title>
<meta name="description" content="Interactive filterable atlas of 20 four-level structure maps, argument flows, 75 coded introductions, and 128 full-text HCI rhetorical notes.">
<style>
:root {
  --paper: #f7f5ef;
  --paper-deep: #efeae0;
  --card: #fcfbf7;
  --ink: #1c2128;
  --ink-sec: #4a5260;
  --ink-muted: #6c7380;
  --line: #dcd6c8;
  --line-strong: #bfb7a5;
  --teal: #173f3c;
  --teal-soft: #e6f0ee;
  --vermilion: #b75b3e;
  --vermilion-soft: #f9ebe5;
  --amber-soft: #fef6e4;
  --amber-line: #e5c378;
  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, "Apple SD Gothic Neo", "Noto Serif KR", serif;
  --sans: "Avenir Next", "Segoe UI", -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
  --mono: "SFMono-Regular", ui-monospace, Menlo, Consolas, monospace;
  --shadow: 0 10px 28px rgba(28, 33, 40, 0.06);
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: var(--sans);
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}
body::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  background-image: radial-gradient(rgba(120, 110, 92, 0.14) 1px, transparent 1px);
  background-size: 22px 22px;
  opacity: 0.45;
  z-index: 0;
}
a { color: var(--teal); text-decoration: none; border-bottom: 1px solid rgba(23, 63, 60, 0.28); }
a:hover { color: var(--vermilion); border-bottom-color: var(--vermilion); }
.wrap {
  position: relative;
  z-index: 1;
  max-width: 1320px;
  margin: 0 auto;
  padding: 28px 24px 72px;
}
.masthead {
  border-bottom: 2px solid var(--ink);
  padding-bottom: 20px;
  margin-bottom: 18px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 18px;
  align-items: end;
}
.eyebrow {
  display: inline-flex;
  flex-wrap: wrap;
  max-width: 100%;
  align-items: center;
  gap: 8px;
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--teal);
  background: var(--teal-soft);
  border: 1px solid #b5d2cc;
  padding: 4px 11px;
  border-radius: 999px;
  margin-bottom: 10px;
}
h1 {
  font-family: var(--serif);
  font-size: clamp(26px, 3.2vw, 40px);
  line-height: 1.15;
  margin: 0 0 8px;
  letter-spacing: -0.015em;
  font-weight: 700;
}
.subtitle {
  margin: 0;
  color: var(--ink-sec);
  font-size: 15px;
  max-width: 820px;
}
.mast-actions {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 10px;
}
.lang-toggle {
  display: inline-flex;
  border: 1.5px solid var(--ink);
  border-radius: 999px;
  overflow: hidden;
  background: var(--card);
}
.lang-toggle button {
  border: 0;
  background: transparent;
  padding: 6px 14px;
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  color: var(--ink-sec);
  font-family: var(--sans);
}
.lang-toggle button.active {
  background: var(--ink);
  color: var(--paper);
}
.nav-links {
  font-size: 12.5px;
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}
.scope-banner {
  background: var(--amber-soft);
  border: 1px solid var(--amber-line);
  border-left: 4px solid var(--vermilion);
  border-radius: 10px;
  padding: 10px 14px;
  font-size: 13px;
  color: var(--ink-sec);
  margin-bottom: 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}
.scope-banner strong { color: var(--ink); }

.filter-panel {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 16px 18px;
  box-shadow: var(--shadow);
  margin-bottom: 20px;
}
.filter-top {
  display: grid;
  grid-template-columns: minmax(220px, 1.5fr) repeat(3, minmax(150px, 1fr)) auto;
  gap: 10px;
  align-items: center;
  margin-bottom: 12px;
}
.filter-top > * { min-width: 0; }
.table-scroll {
  width: 100%;
  overflow-x: auto;
  border-radius: 14px;
}
.input-box, select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--line-strong);
  border-radius: 8px;
  background: #ffffff;
  color: var(--ink);
  font-size: 13.5px;
  font-family: var(--sans);
}
.input-box:focus, select:focus {
  outline: 2px solid var(--teal);
  border-color: var(--teal);
}
.btn-reset {
  padding: 8px 13px;
  border-radius: 8px;
  border: 1px solid var(--line-strong);
  background: var(--paper-deep);
  color: var(--ink);
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
}
.btn-reset:hover { background: #e3dccd; }

.route-bar, .subset-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
}
.route-bar { margin-bottom: 10px; }
.bar-label {
  font-size: 11.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-muted);
  margin-right: 4px;
}
.chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: #ffffff;
  color: var(--ink-sec);
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.14s ease;
  font-family: var(--sans);
}
.chip:hover { border-color: var(--ink-sec); color: var(--ink); }
.chip.active {
  background: var(--teal);
  border-color: var(--teal);
  color: #ffffff;
}
.chip .dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
}
.chip.active .dot { box-shadow: 0 0 0 1.5px #ffffff; }

.tabs-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  border-bottom: 1.5px solid var(--line-strong);
  margin-bottom: 18px;
}
.tabs {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
}
.tab-btn {
  border: 1px solid transparent;
  border-bottom: 0;
  background: transparent;
  padding: 10px 16px;
  font-size: 14px;
  font-weight: 700;
  color: var(--ink-sec);
  cursor: pointer;
  border-radius: 10px 10px 0 0;
  font-family: var(--serif);
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.tab-btn:hover { color: var(--ink); background: rgba(239, 234, 224, 0.55); }
.tab-btn.active {
  background: var(--card);
  color: var(--ink);
  border-color: var(--line-strong);
  box-shadow: 0 2px 0 var(--card);
}
.tab-count {
  font-family: var(--mono);
  font-size: 11.5px;
  padding: 1px 7px;
  border-radius: 999px;
  background: var(--paper-deep);
  color: var(--ink-sec);
}
.tab-btn.active .tab-count {
  background: var(--teal);
  color: #ffffff;
}
.status-summary {
  font-size: 12.5px;
  color: var(--ink-muted);
  font-weight: 600;
  padding-bottom: 6px;
}

.subfilter-box {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 12px 16px;
  margin-bottom: 16px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.role-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: var(--mono);
  font-weight: 700;
  font-size: 11.5px;
  color: #ffffff;
  border-radius: 5px;
  padding: 2px 7px;
}

/* Flows View */
.family-group {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 16px 18px;
  margin-bottom: 14px;
}
.family-title {
  font-family: var(--serif);
  font-size: 16px;
  font-weight: 700;
  margin: 0 0 12px;
  color: var(--ink);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.flow-row {
  display: grid;
  grid-template-columns: 230px 1fr auto;
  gap: 14px;
  align-items: center;
  padding: 10px 0;
  border-top: 1px dashed var(--line);
}
.flow-row:first-of-type { border-top: 0; padding-top: 2px; }
.flow-meta strong { font-size: 13.5px; display: block; }
.flow-meta span { font-size: 12px; color: var(--ink-muted); }
.flow-chain {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.flow-node {
  padding: 5px 11px;
  border-radius: 7px;
  color: #ffffff;
  font-size: 12px;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}
.flow-node code {
  font-family: var(--mono);
  font-size: 10.5px;
  background: rgba(255,255,255,0.22);
  padding: 1px 4px;
  border-radius: 3px;
}
.flow-arrow { color: var(--ink-muted); font-weight: 700; font-size: 13px; }
.inspect-btn {
  padding: 5px 10px;
  border-radius: 7px;
  border: 1px solid var(--line-strong);
  background: #ffffff;
  color: var(--teal);
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
}
.inspect-btn:hover { background: var(--teal); color: #ffffff; border-color: var(--teal); }

/* Spines & Outline Matcher */
.matcher-card {
  background: var(--card);
  border: 1.5px solid var(--teal);
  border-radius: 14px;
  padding: 16px 18px;
  margin-bottom: 18px;
  box-shadow: var(--shadow);
}
.matcher-card h2 {
  font-family: var(--serif);
  font-size: 18px;
  margin: 0 0 6px;
}
.matcher-grid {
  display: grid;
  grid-template-columns: 1fr 1.15fr;
  gap: 16px;
  margin-top: 10px;
}
.matcher-card textarea {
  width: 100%;
  min-height: 132px;
  border: 1px solid var(--line-strong);
  border-radius: 8px;
  padding: 10px;
  font-family: var(--mono);
  font-size: 12.5px;
  background: #ffffff;
  color: var(--ink);
  resize: vertical;
}
.match-result-item {
  border: 1px solid var(--line);
  background: #ffffff;
  border-radius: 9px;
  padding: 9px 12px;
  margin-bottom: 8px;
}
.spine-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  overflow: hidden;
}
.spine-table th, .spine-table td {
  padding: 9px 12px;
  text-align: left;
  border-bottom: 1px solid var(--line);
  font-size: 12.5px;
}
.spine-table th {
  background: var(--paper-deep);
  font-size: 11.5px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-sec);
}
.sec-blocks { display: flex; gap: 4px; flex-wrap: wrap; }
.sec-pill {
  font-family: var(--mono);
  font-size: 11px;
  font-weight: 700;
  color: #ffffff;
  padding: 3px 8px;
  border-radius: 4px;
  cursor: help;
}

/* Introductions View */
.kpi-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 12px;
  margin-bottom: 16px;
}
.kpi-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 12px 15px;
}
.kpi-val {
  font-family: var(--serif);
  font-size: 24px;
  font-weight: 700;
  color: var(--teal);
  line-height: 1.15;
}
.kpi-lbl { font-size: 12px; color: var(--ink-sec); margin-top: 3px; }
.intro-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(390px, 1fr));
  gap: 12px;
}
.intro-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.move-seq { display: flex; flex-wrap: wrap; gap: 4px; align-items: center; }
.move-pill {
  font-family: var(--mono);
  font-size: 11.5px;
  font-weight: 700;
  color: #ffffff;
  padding: 2px 8px;
  border-radius: 5px;
}

/* Notes Grid */
.notes-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
  gap: 14px;
}
.note-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 13px;
  padding: 15px 16px;
  display: flex;
  flex-direction: column;
  gap: 9px;
  transition: transform 0.14s ease, border-color 0.14s ease;
}
.note-card:hover {
  border-color: var(--line-strong);
  transform: translateY(-1px);
}
.note-top {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  align-items: center;
  flex-wrap: wrap;
}
.id-tag {
  font-family: var(--mono);
  font-size: 12px;
  font-weight: 700;
  background: var(--paper-deep);
  padding: 2px 8px;
  border-radius: 5px;
}
.badge {
  font-size: 11px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  border: 1px solid transparent;
}
.badge-award { background: #fef3c7; color: #92400e; border-color: #f59e0b; }
.badge-smap { background: var(--teal-soft); color: var(--teal); border-color: #9cc9bb; }
.badge-uncited { background: #f3f4f6; color: #4b5563; border-color: #d1d5db; }
.note-title {
  font-family: var(--serif);
  font-size: 16.5px;
  font-weight: 700;
  line-height: 1.3;
  margin: 0;
}
.note-authors { font-size: 12px; color: var(--ink-muted); }
.note-summary { font-size: 13px; color: var(--ink-sec); margin: 0; }
.note-decisions {
  margin: 0;
  padding-left: 17px;
  font-size: 12.3px;
  color: var(--ink-sec);
}
.note-decisions li { margin-bottom: 3px; }
.profile-bar {
  display: flex;
  height: 12px;
  border-radius: 4px;
  overflow: hidden;
  border: 1px solid var(--line);
}
.note-footer {
  margin-top: auto;
  padding-top: 8px;
  border-top: 1px dashed var(--line);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  font-size: 12px;
}

/* Modal Drawer */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(28, 33, 40, 0.52);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
  z-index: 50;
}
.modal-backdrop.open { display: flex; }
.modal {
  background: var(--card);
  border: 1.5px solid var(--ink);
  border-radius: 16px;
  max-width: 780px;
  width: 100%;
  max-height: 88vh;
  overflow-y: auto;
  padding: 22px 24px;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.25);
}
.modal-close {
  float: right;
  border: 1px solid var(--line-strong);
  background: var(--paper-deep);
  border-radius: 8px;
  padding: 4px 10px;
  font-weight: 700;
  cursor: pointer;
}
.empty-state {
  text-align: center;
  padding: 44px 20px;
  background: var(--card);
  border: 1px dashed var(--line-strong);
  border-radius: 14px;
  color: var(--ink-muted);
}

@media (max-width: 880px) {
  .wrap { padding: 18px 14px 56px; }
  .masthead { grid-template-columns: 1fr; }
  .mast-actions { align-items: flex-start; }
  .filter-top { grid-template-columns: 1fr 1fr; }
  .flow-row { grid-template-columns: 1fr; gap: 8px; }
  .matcher-grid { grid-template-columns: 1fr; }
  .notes-grid, .intro-list { grid-template-columns: 1fr; }
}
@media (max-width: 560px) {
  .filter-top { grid-template-columns: 1fr; }
  .eyebrow { font-size: 10px; letter-spacing: 0.05em; border-radius: 12px; }
  .tab-btn { padding: 8px 11px; font-size: 13px; }
}
</style>
</head>
<body>
<div class="wrap">
  <header class="masthead">
    <div>
      <div class="eyebrow" id="ui-eyebrow">PURPOSIVE ARCHIVE ATLAS · OFFLINE &amp; REPRODUCIBLE</div>
      <h1 id="ui-title">HCI Academic Writing Atlas</h1>
      <p class="subtitle" id="ui-subtitle">Filter across 20 argument flows, coded section spines, 75 introduction move sequences, and 128 full-text rhetorical analysis notes.</p>
    </div>
    <div class="mast-actions">
      <div class="lang-toggle" role="group" aria-label="Language switch">
        <button type="button" id="lang-en" class="active">EN</button>
        <button type="button" id="lang-ko">한국어</button>
      </div>
      <nav class="nav-links">
        <a href="../README.md" id="link-readme">README</a>
        <a href="../research/ANALYSIS-REPORT.md" id="link-report">Analysis Report</a>
        <a href="../research/structure-maps/README.md" id="link-maps">S01–S20 Maps</a>
        <a href="../skills/hci-academic-writing/references/architectures.md" id="link-arch">Architecture Guide</a>
      </nav>
    </div>
  </header>

  <div class="scope-banner" id="ui-scope">
    <span><strong>Epistemic scope:</strong> Purposive teaching archive analyzed with AI assistance. Use these structures and moves as conditional starting points and questions, never as venue frequencies or mandatory templates.</span>
  </div>

  <section class="filter-panel" aria-label="Filters">
    <div class="filter-top">
      <input type="search" id="f-q" class="input-box" placeholder="Search ID (P01, S14), title, author, method, flow step, writing decision…">
      <select id="f-venue" aria-label="Filter by venue"></select>
      <select id="f-family" aria-label="Filter by structural family"></select>
      <select id="f-motif" aria-label="Filter by guardrail motif"></select>
      <button type="button" class="btn-reset" id="btn-reset">Reset</button>
    </div>
    <div class="route-bar" id="route-chips"></div>
    <div class="subset-bar" id="subset-chips"></div>
  </section>

  <div class="tabs-row">
    <div class="tabs" role="tablist">
      <button type="button" class="tab-btn active" data-tab="flows" id="tab-flows"><span class="lbl">Argument Flows</span> <span class="tab-count" id="cnt-flows">20</span></button>
      <button type="button" class="tab-btn" data-tab="spines" id="tab-spines"><span class="lbl">Section Spines &amp; Matcher</span> <span class="tab-count" id="cnt-spines">20</span></button>
      <button type="button" class="tab-btn" data-tab="intros" id="tab-intros"><span class="lbl">Introduction Moves</span> <span class="tab-count" id="cnt-intros">75</span></button>
      <button type="button" class="tab-btn" data-tab="notes" id="tab-notes"><span class="lbl">128 Analysis Notes</span> <span class="tab-count" id="cnt-notes">128</span></button>
    </div>
    <div class="status-summary" id="status-summary"></div>
  </div>

  <main id="view-root"></main>
</div>

<div class="modal-backdrop" id="modal-backdrop" role="dialog" aria-modal="true">
  <div class="modal" id="modal-body"></div>
</div>

<script id="atlas-data" type="application/json">__ATLAS_JSON__</script>
<script>
(() => {
  const DATA = JSON.parse(document.getElementById("atlas-data").textContent);

  const ROUTE_COLORS = {
    artifact: "#1d4ed8", qualitative: "#0f766e", quantitative: "#b45309",
    conceptual: "#6d28d9", review: "#be185d", design: "#15803d",
    method: "#0369a1", resource: "#7c5238"
  };
  const ROLE_COLORS = {
    O: "#64748b", L: "#0369a1", M: "#0f766e", A: "#1d4ed8",
    F: "#b45309", D: "#6d28d9", C: "#78716c"
  };
  const MOVE_COLORS = {
    H: "#64748b", P: "#0369a1", G: "#b91c1c", Q: "#a16207", R: "#1d4ed8",
    S: "#0f766e", M: "#15803d", F: "#c2410c", C: "#7e22ce", O: "#9d174d"
  };
  const PROFILE_ROLE_COLORS = {
    "Opening / Framing": "#64748b",
    "Literature / Background": "#0369a1",
    "Methods / Formative": "#0f766e",
    "Artifact / Concept Development": "#1d4ed8",
    "Findings / Evaluation": "#b45309",
    "Discussion / Closing": "#6d28d9"
  };

  const FAMILY_ORDER = [
    "artifact_capability", "empirical_comparison", "situated_sociotechnical",
    "design_rtd", "participatory_action", "conceptual_theoretical",
    "critical_normative_historical", "method_measurement",
    "resource_benchmark", "literature_synthesis"
  ];

  const I18N = {
    en: {
      eyebrow: "PURPOSIVE ARCHIVE ATLAS · OFFLINE & REPRODUCIBLE",
      title: "HCI Academic Writing Atlas",
      subtitle: "Filter across 20 argument flows, coded section spines, 75 introduction move sequences, and 128 full-text rhetorical analysis notes.",
      scope: "<strong>Epistemic scope:</strong> Purposive teaching archive analyzed with AI assistance. Use these structures and moves as conditional starting points and questions, never as venue frequencies or mandatory templates.",
      searchPh: "Search ID (P01, S14), title, author, method, flow step, writing decision…",
      reset: "Reset filters",
      allVenues: "All venues (7)",
      allFamilies: "All structural families (S01–S20)",
      allMotifs: "All guardrail motifs",
      routeLbl: "Route:",
      subsetLbl: "Lens:",
      allRoutes: "All (128)",
      subsets: {
        all: "All 128 papers",
        mapped: "S01–S20 mapped (20)",
        intro: "Coded intros (75)",
        measured: "Body-measured (12)",
        award: "Verified award (42)",
        uncited: "Uncited in skill (39)"
      },
      tabs: {
        flows: "Argument Flows",
        spines: "Section Spines & Matcher",
        intros: "Introduction Moves",
        notes: "128 Analysis Notes"
      },
      routes: {
        artifact: "Artifact", qualitative: "Qualitative", quantitative: "Quantitative",
        conceptual: "Conceptual", review: "Review", design: "Design / RtD",
        method: "Method", resource: "Resource"
      },
      families: {
        artifact_capability: "Artifact / capability",
        empirical_comparison: "Empirical / sequential",
        situated_sociotechnical: "Situated / documentary",
        design_rtd: "Design / RtD",
        participatory_action: "Participatory / action",
        conceptual_theoretical: "Conceptual / theoretical",
        critical_normative_historical: "Critical / historical",
        method_measurement: "Method / framework",
        resource_benchmark: "Dataset / resource",
        literature_synthesis: "Literature synthesis"
      },
      roles: {
        O: "Opening", L: "Literature", M: "Method",
        A: "Artifact / concept", F: "Findings", D: "Discussion", C: "Conclusion"
      },
      moves: {
        H: "Territory / stakes", P: "Prior work", G: "Gap / problem", Q: "Question / aim",
        R: "Paper's response", S: "Stance / scope", M: "Method preview", F: "Findings preview",
        C: "Contributions", O: "Roadmap"
      },
      groups: {
        all: "All groups",
        systems_resources: "Systems & resources",
        empirical: "Empirical (qual + quant)",
        design_conceptual: "Design & conceptual",
        review_method: "Reviews & methods"
      },
      inspect: "Inspect",
      empty: "No records match the active filters. Try clearing one filter chip or search term.",
      roleFilterHint: "Require functional role in flow/spine:",
      moveFilterHint: "Require move(s) in introduction:",
      matcherTitle: "Compare Your Manuscript Outline Against S01–S20 (Browser-Local)",
      matcherDesc: "Paste LaTeX \\section{...} / \\firstsection{...} lines (or plain headings, one per line) or a role code string like OLMAFDC. Nothing leaves your browser.",
      matcherSampleBtn: "Load VGTC / system sample"
    },
    ko: {
      eyebrow: "의도적 표본 아카이브 아틀라스 · 오프라인 · 재현 가능",
      title: "HCI 학술 글쓰기 인터랙티브 아틀라스",
      subtitle: "논증 흐름 20편(S01–S20), 최상위 섹션 척추, 도입부 Move 75편, 전문 수사학 분석 노트 128편을 조건별로 교차 탐색합니다.",
      scope: "<strong>인식론적 범위:</strong> AI 보조로 분석·검토한 의도적 교육용 아카이브입니다. 학회 출판 비율이나 필수 템플릿이 아니라, 기여에 맞는 구조를 고르기 위한 조건부 출발점으로만 활용하십시오.",
      searchPh: "ID(P01, S14), 제목, 저자, 연구 방법, 흐름 단계, 집필 포인트 검색…",
      reset: "필터 초기화",
      allVenues: "전체 학회 (7)",
      allFamilies: "전체 구조 패밀리 (S01–S20)",
      allMotifs: "전체 가드레일 모티프",
      routeLbl: "기여 경로:",
      subsetLbl: "범위:",
      allRoutes: "전체 (128)",
      subsets: {
        all: "전체 128편",
        mapped: "심층 구조 지도 (20)",
        intro: "도입부 코딩 (75)",
        measured: "본문 분량 계측 (12)",
        award: "수상 확인 (42)",
        uncited: "스킬 미인용 노트 (39)"
      },
      tabs: {
        flows: "논증 흐름 (Flows)",
        spines: "구조 척추 & 내 원고 비교",
        intros: "도입부 Move (75)",
        notes: "분석 노트 (128)"
      },
      routes: {
        artifact: "아티팩트", qualitative: "질적 연구", quantitative: "양적 실험",
        conceptual: "개념 · 이론", review: "문헌 리뷰", design: "디자인 · RtD",
        method: "방법 · 측정", resource: "데이터셋 · 자원"
      },
      families: {
        artifact_capability: "아티팩트 · 역량",
        empirical_comparison: "실증 · 순차 탐구",
        situated_sociotechnical: "사회기술 · 문헌기록",
        design_rtd: "디자인 · RtD",
        participatory_action: "참여 · 실행연구",
        conceptual_theoretical: "개념 · 이론",
        critical_normative_historical: "비판 · 역사 계보",
        method_measurement: "방법 · 평가 프레임워크",
        resource_benchmark: "데이터셋 · 자원",
        literature_synthesis: "문헌 종합"
      },
      roles: {
        O: "도입", L: "문헌", M: "방법",
        A: "아티팩트 · 개념", F: "결과 · 평가", D: "논의", C: "결론"
      },
      moves: {
        H: "영역 · 중요성", P: "선행 연구", G: "공백 · 문제", Q: "질문 · 목표",
        R: "이 논문의 응답", S: "입장 · 범위", M: "방법 예고", F: "결과 예고",
        C: "기여 진술", O: "로드맵"
      },
      groups: {
        all: "전체 기여군",
        systems_resources: "시스템 · 자원",
        empirical: "실증 (질적 + 양적)",
        design_conceptual: "디자인 · 개념",
        review_method: "리뷰 · 방법론"
      },
      inspect: "상세 보기",
      empty: "선택한 필터에 맞는 항목이 없습니다. 필터 칩이나 검색어를 완화해 보세요.",
      roleFilterHint: "포함할 기능 역할 필터:",
      moveFilterHint: "반드시 포함할 도입부 Move:",
      matcherTitle: "내 원고 목차와 S01–S20 구조 지도 즉시 비교 (브라우저 로컬)",
      matcherDesc: "LaTeX \\section{...} 또는 \\firstsection{...} 줄(혹은 줄바꿈된 섹션 제목, 또는 OLMAFDC 역할 문자열)을 붙여 넣으면 편집 거리 기준으로 가장 가까운 구조 지도를 보여 줍니다.",
      matcherSampleBtn: "예시 목차 불러오기"
    }
  };

  const state = {
    lang: "en",
    tab: "flows",
    q: "",
    route: "all",
    venue: "all",
    family: "all",
    motif: "all",
    subset: "all",
    reqRoles: new Set(),
    reqMoves: new Set(),
    introGroup: "all",
    outlineInput: "\\firstsection{Introduction}\n\\section{Related Work}\n\\section{Formative Study}\n\\section{System Walkthrough}\n\\section{User Study}\n\\section{Results}\n\\section{Discussion}\n\\section{Conclusion}"
  };

  const paperByShort = Object.fromEntries(DATA.papers.map(p => [p.short_id, p]));
  const mapById = Object.fromEntries(DATA.maps.map(m => [m.id, m]));

  function esc(s) {
    return String(s ?? "").replace(/[&<>"']/g, ch => (
      {"&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"}[ch]
    ));
  }

  function collapse(seq) {
    let out = "";
    for (let i = 0; i < seq.length; i++) {
      if (i === 0 || seq[i - 1] !== seq[i]) out += seq[i];
    }
    return out;
  }

  function levenshteinOps(a, b) {
    const n = a.length, m = b.length;
    const d = Array.from({length: n + 1}, () => new Array(m + 1).fill(0));
    for (let i = 0; i <= n; i++) d[i][0] = i;
    for (let j = 0; j <= m; j++) d[0][j] = j;
    for (let i = 1; i <= n; i++) {
      for (let j = 1; j <= m; j++) {
        d[i][j] = Math.min(
          d[i - 1][j] + 1,
          d[i][j - 1] + 1,
          d[i - 1][j - 1] + (a[i - 1] !== b[j - 1] ? 1 : 0)
        );
      }
    }
    const ops = [];
    let i = n, j = m;
    while (i > 0 || j > 0) {
      if (i > 0 && j > 0 && d[i][j] === d[i - 1][j - 1] + (a[i - 1] !== b[j - 1] ? 1 : 0)) {
        if (a[i - 1] !== b[j - 1]) ops.push(["replace", a[i - 1], b[j - 1]]);
        i--; j--;
      } else if (i > 0 && d[i][j] === d[i - 1][j] + 1) {
        ops.push(["only_mine", a[i - 1], ""]);
        i--;
      } else {
        ops.push(["only_map", "", b[j - 1]]);
        j--;
      }
    }
    return {dist: d[n][m], ops: ops.reverse()};
  }

  const SKIP_RE = /acknowledg|references|bibliograph|appendix|appendices|supplementa|disclosure|\b(?:ai|genai|generative ai|llm)\b.*\b(?:use|usage)\b|ethics.*statement|ethics and data|author contributions?|^funding$|data availability|conflicts? of interest|competing interests/i;
  const ROLE_RULES = [
    ["O", /\bintroduction\b|^motivation$/i],
    ["C", /\bconclu|closing remarks|final remarks/i],
    ["D", /discussion|implication|limitation|future work|lessons|reflection|recommendation|provocation|design consideration/i],
    ["L", /related work|related research|background|literature|prior work|theoretical|foundation|research site|context/i],
    ["M", /method|(?:study|experiment(?:al)?|evaluation)\s+(?:design|setup|overview)|estimands?|procedure|participants|data collection|formative|need[- ]finding|research design|positionality|corpus|protocol|ideation|co-?design|design process|design workshop/i],
    ["F", /result|finding|evaluation|\bexperiments?\b|\bstud(?:y|ies)\b|validation|performance|benchmark|analysis|statistic/i],
    ["A", /system|design|implementation|architecture|interface|toolkit|prototype|dataset|framework|model|technique|algorithm|concept|overview|pipeline|scenario|walkthrough/i]
  ];
  const BARE_STUDY_RE = /^(?:user\s+|empirical\s+|experimental\s+|pilot\s+|controlled\s+)?(?:stud(?:y|ies)|experiments?)$/i;
  const RESULTS_RE = /\b(?:results?|findings?)\b/i;

  function parseUserOutline(raw) {
    const trimmed = raw.trim();
    if (!trimmed) return [];
    if (/^[OLMAFDC]{2,20}$/i.test(trimmed)) {
      return trimmed.toUpperCase().split("").map((r, idx) => ({title: `Section ${idx + 1}`, role: r}));
    }
    const cleaned = trimmed.split(/\r?\n/).map(line => line.replace(/(?<!\\)%.*$/, "").trim()).filter(Boolean).join("\n");
    const cut = cleaned.split(/\\(?:appendix|backmatter|printbibliography)\b|\\begin\s*\{(?:appendices|thebibliography)\}|\\bibliography\s*\{/)[0];
    const secRe = /\\(?:first)?section\*?\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}/g;
    let titles = [];
    let m;
    while ((m = secRe.exec(cut)) !== null) {
      titles.push(m[1]);
    }
    if (!titles.length) {
      titles = cut.split(/\r?\n/).map(s => s.replace(/^\d+[\.)\s-]+/, "").trim()).filter(Boolean);
    }
    const secs = [];
    for (const rawT of titles) {
      const t = rawT.replace(/\\([&%$#_])/g, "$1").replace(/\\[a-zA-Z]+\*?\s*(\[[^\]]*\])?/g, " ").replace(/[{}~]/g, " ").replace(/\s+/g, " ").trim();
      if (!t || SKIP_RE.test(t)) continue;
      let role = "?";
      for (const [r, pat] of ROLE_RULES) {
        if (pat.test(t)) { role = r; break; }
      }
      secs.push({title: t, role});
    }
    for (let i = 0; i < secs.length - 1; i++) {
      if (secs[i].role === "F" && BARE_STUDY_RE.test(secs[i].title) && RESULTS_RE.test(secs[i + 1].title)) {
        secs[i].role = "M";
      }
    }
    const cIdx = secs.findIndex(s => s.role === "C");
    return cIdx >= 0 ? secs.slice(0, cIdx + 1) : secs;
  }

  function paperMatches(p) {
    if (state.route !== "all" && p.route !== state.route) return false;
    if (state.venue !== "all") {
      if (state.venue === "Other") {
        if (p.venue !== "COMPASS" && p.venue !== "Findings of EMNLP") return false;
      } else if (p.venue !== state.venue) return false;
    }
    if (state.family !== "all") {
      const sm = p.s_map ? mapById[p.s_map] : null;
      if (!sm || sm.family !== state.family) return false;
    }
    if (state.motif !== "all" && !p.motifs.includes(state.motif)) return false;
    if (state.subset === "mapped" && !p.s_map) return false;
    if (state.subset === "intro" && !p.intro) return false;
    if (state.subset === "measured" && !p.profile) return false;
    if (state.subset === "award" && !p.award_verified) return false;
    if (state.subset === "uncited" && p.cited_count > 0) return false;

    if (state.q) {
      const sm = p.s_map ? mapById[p.s_map] : null;
      const flowTxt = sm ? sm.flow_nodes.map(n => n[0] + " " + n[1]).join(" ") + " " + sm.sections.map(s => s[0]).join(" ") : "";
      const hay = [
        p.id, p.short_id, p.s_map || "", p.title, p.authors.join(" "),
        p.venue, p.year, p.route, p.knowledge_object, p.method,
        p.selection_reason, p.arch_summary, p.decisions.join(" "), flowTxt
      ].join(" ").toLowerCase();
      if (!hay.includes(state.q.toLowerCase())) return false;
    }
    return true;
  }

  function renderControls() {
    const t = I18N[state.lang];
    document.documentElement.lang = state.lang;
    document.getElementById("ui-eyebrow").textContent = t.eyebrow;
    document.getElementById("ui-title").textContent = t.title;
    document.getElementById("ui-subtitle").textContent = t.subtitle;
    document.getElementById("ui-scope").innerHTML = `<span>${t.scope}</span>`;
    document.getElementById("f-q").placeholder = t.searchPh;
    document.getElementById("btn-reset").textContent = t.reset;
    document.getElementById("link-readme").setAttribute("href", state.lang === "ko" ? "../README.ko.md" : "../README.md");

    document.getElementById("lang-en").classList.toggle("active", state.lang === "en");
    document.getElementById("lang-ko").classList.toggle("active", state.lang === "ko");

    // Venue select
    const vSel = document.getElementById("f-venue");
    const venues = ["CHI", "CSCW", "DIS", "IUI", "UIST", "Other"];
    vSel.innerHTML = `<option value="all">${esc(t.allVenues)}</option>` +
      venues.map(v => `<option value="${v}" ${state.venue === v ? "selected" : ""}>${v}</option>`).join("");

    // Family select
    const fSel = document.getElementById("f-family");
    fSel.innerHTML = `<option value="all">${esc(t.allFamilies)}</option>` +
      FAMILY_ORDER.map(f => `<option value="${f}" ${state.family === f ? "selected" : ""}>${esc(t.families[f])}</option>`).join("");

    // Motif select
    const mSel = document.getElementById("f-motif");
    mSel.innerHTML = `<option value="all">${esc(t.allMotifs)}</option>` +
      DATA.motifs.map(m => `<option value="${m.id}" ${state.motif === m.id ? "selected" : ""}>${esc(m.label)}</option>`).join("");

    // Route chips
    const rBar = document.getElementById("route-chips");
    const routes = Object.keys(ROUTE_COLORS);
    rBar.innerHTML = `<span class="bar-label">${esc(t.routeLbl)}</span>` +
      `<button type="button" class="chip ${state.route === "all" ? "active" : ""}" data-route="all">${esc(t.allRoutes)}</button>` +
      routes.map(r => {
        const cnt = DATA.papers.filter(p => p.route === r).length;
        return `<button type="button" class="chip ${state.route === r ? "active" : ""}" data-route="${r}">` +
               `<span class="dot" style="background:${ROUTE_COLORS[r]}"></span>${esc(t.routes[r])} (${cnt})</button>`;
      }).join("");

    // Subset chips
    const sBar = document.getElementById("subset-chips");
    sBar.innerHTML = `<span class="bar-label">${esc(t.subsetLbl)}</span>` +
      Object.entries(t.subsets).map(([k, lbl]) =>
        `<button type="button" class="chip ${state.subset === k ? "active" : ""}" data-subset="${k}">${esc(lbl)}</button>`
      ).join("");

    // Tabs
    for (const k of ["flows", "spines", "intros", "notes"]) {
      const btn = document.getElementById(`tab-${k}`);
      btn.classList.toggle("active", state.tab === k);
      btn.querySelector(".lbl").textContent = t.tabs[k];
    }
  }

  function render() {
    renderControls();
    const t = I18N[state.lang];
    const matchedPapers = DATA.papers.filter(paperMatches);
    const matchedShorts = new Set(matchedPapers.map(p => p.short_id));

    const matchedMaps = DATA.maps.filter(m => {
      if (!matchedShorts.has(m.short_paper_id)) return false;
      if (state.reqRoles.size) {
        const rolesInMap = new Set([
          ...m.sequence.split(""),
          ...m.flow_nodes.map(n => n[2])
        ]);
        for (const r of state.reqRoles) {
          if (!rolesInMap.has(r)) return false;
        }
      }
      return true;
    });

    const matchedIntros = matchedPapers.filter(p => {
      if (!p.intro) return false;
      if (state.introGroup !== "all" && p.intro.group !== state.introGroup) return false;
      for (const mv of state.reqMoves) {
        if (!p.intro.raw.includes(mv)) return false;
      }
      return true;
    });

    document.getElementById("cnt-flows").textContent = matchedMaps.length;
    document.getElementById("cnt-spines").textContent = matchedMaps.length;
    document.getElementById("cnt-intros").textContent = matchedIntros.length;
    document.getElementById("cnt-notes").textContent = matchedPapers.length;

    document.getElementById("status-summary").textContent = state.lang === "ko"
      ? `논문 ${matchedPapers.length}/128 · 구조 지도 ${matchedMaps.length}/20 · 도입부 ${matchedIntros.length}/75`
      : `Showing ${matchedPapers.length}/128 notes · ${matchedMaps.length}/20 maps · ${matchedIntros.length}/75 intros`;

    const root = document.getElementById("view-root");
    if (state.tab === "flows") {
      renderFlows(root, matchedMaps, t);
    } else if (state.tab === "spines") {
      renderSpines(root, matchedMaps, t);
    } else if (state.tab === "intros") {
      renderIntros(root, matchedIntros, t);
    } else {
      renderNotes(root, matchedPapers, t);
    }
  }

  function roleFilterStripHtml(t) {
    return `<div class="subfilter-box"><span class="bar-label">${esc(t.roleFilterHint)}</span>` +
      Object.entries(t.roles).map(([code, lbl]) => {
        const on = state.reqRoles.has(code);
        return `<button type="button" class="chip ${on ? "active" : ""}" data-req-role="${code}">` +
               `<span class="dot" style="background:${ROLE_COLORS[code]}"></span><code>${code}</code> ${esc(lbl)}</button>`;
      }).join("") + `</div>`;
  }

  function renderFlows(root, maps, t) {
    let html = roleFilterStripHtml(t);
    if (!maps.length) {
      root.innerHTML = html + `<div class="empty-state">${esc(t.empty)}</div>`;
      return;
    }
    for (const fam of FAMILY_ORDER) {
      const fmaps = maps.filter(m => m.family === fam);
      if (!fmaps.length) continue;
      html += `<section class="family-group"><h2 class="family-title"><span>${esc(t.families[fam])}</span>` +
              `<span style="font-family:var(--mono);font-size:12px;color:var(--ink-muted)">${fmaps.map(m => m.id).join(", ")}</span></h2>`;
      for (const m of fmaps) {
        const nodesHtml = m.flow_nodes.map((n, idx) => {
          const lbl = state.lang === "ko" ? n[1] : n[0];
          const role = n[2];
          const node = `<span class="flow-node" style="background:${ROLE_COLORS[role]}" title="${esc(t.roles[role])}"><code>${role}</code>${esc(lbl)}</span>`;
          return idx + 1 < m.flow_nodes.length ? node + `<span class="flow-arrow">→</span>` : node;
        }).join("");
        html += `<div class="flow-row">` +
          `<div class="flow-meta"><strong><a href="${esc(m.href)}">${esc(m.id)} · ${esc(m.paper_label)}</a></strong>` +
          `<span>${esc(m.short_paper_id)} · ${esc(m.venue)} ${m.year} · ${esc(t.routes[m.route])} · spine <code>${esc(m.collapsed_spine)}</code></span></div>` +
          `<div class="flow-chain">${nodesHtml}</div>` +
          `<button type="button" class="inspect-btn" data-inspect="${esc(m.short_paper_id)}">${esc(t.inspect)}</button>` +
          `</div>`;
      }
      html += `</section>`;
    }
    root.innerHTML = html;
  }

  function renderSpines(root, maps, t) {
    const parsed = parseUserOutline(state.outlineInput);
    const userSpine = collapse(parsed.filter(s => s.role !== "?").map(s => s.role).join(""));
    const ranked = DATA.maps.map(m => {
      const {dist, ops} = levenshteinOps(userSpine, m.collapsed_spine);
      const norm = dist / Math.max(userSpine.length, m.collapsed_spine.length, 1);
      return {m, norm, ops};
    }).sort((a, b) => a.norm - b.norm || a.m.id.localeCompare(b.m.id)).slice(0, 4);

    const parsedHtml = parsed.map((s, i) =>
      `<span class="chip" style="cursor:default"><span class="role-badge" style="background:${ROLE_COLORS[s.role] || "#9ca3af"}">${esc(s.role)}</span> ${i + 1}. ${esc(s.title)}</span>`
    ).join(" ");

    const matchesHtml = userSpine ? ranked.map(({m, norm, ops}) => {
      const diffTxt = ops.length === 0
        ? (state.lang === "ko" ? "최상위 역할 순서 동일 (하위섹션·문단 의존성 비교 권장)" : "Same collapsed role order (compare subsection/paragraph dependencies)")
        : ops.map(([kind, mine, theirs]) => {
            if (kind === "replace") return `${mine} ↔ ${theirs}`;
            if (kind === "only_mine") return `+${mine} (yours)`;
            return `+${theirs} (${m.id})`;
          }).join(" · ");
      return `<div class="match-result-item">` +
        `<div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">` +
        `<strong><a href="${esc(m.href)}">${esc(m.id)} ${esc(m.paper_label)}</a> · <span style="color:var(--ink-sec);font-weight:500">${esc(t.families[m.family])}</span></strong>` +
        `<code style="font-family:var(--mono);font-size:12px">spine ${esc(m.collapsed_spine)} · dist ${norm.toFixed(3)}</code></div>` +
        `<div style="font-size:12px;color:var(--ink-sec);margin-top:3px">${esc(diffTxt)}</div></div>`;
    }).join("") : `<div class="empty-state">Enter headings or role codes (e.g. OLMAFDC) to compare.</div>`;

    let html = `<section class="matcher-card">` +
      `<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">` +
      `<h2>${esc(t.matcherTitle)}</h2>` +
      `<button type="button" class="btn-reset" id="btn-sample-outline">${esc(t.matcherSampleBtn)}</button></div>` +
      `<p style="margin:0;font-size:13px;color:var(--ink-sec)">${esc(t.matcherDesc)}</p>` +
      `<div class="matcher-grid">` +
      `<div><textarea id="outline-textarea" aria-label="LaTeX outline input">${esc(state.outlineInput)}</textarea>` +
      `<div style="margin-top:8px;display:flex;flex-wrap:wrap;gap:5px">${parsedHtml}</div>` +
      `<div style="margin-top:6px;font-size:12px;font-family:var(--mono);color:var(--teal)">Collapsed spine: <strong>${esc(userSpine || "(empty)")}</strong></div></div>` +
      `<div>${matchesHtml}</div></div></section>`;

    html += roleFilterStripHtml(t);
    if (!maps.length) {
      root.innerHTML = html + `<div class="empty-state">${esc(t.empty)}</div>`;
      bindMatcherInput();
      return;
    }

    html += `<div class="table-scroll"><table class="spine-table"><thead><tr>` +
      `<th>Map</th><th>${state.lang === "ko" ? "패밀리" : "Family"}</th>` +
      `<th>${state.lang === "ko" ? "원문 최상위 섹션 (마우스 오버로 제목 확인)" : "Top-level sections (hover for source heading)"}</th>` +
      `<th>Spine</th><th>Dist(OLMFDC)</th><th>Nearest</th><th></th></tr></thead><tbody>`;

    for (const m of maps) {
      const blocks = m.sections.map(([secTitle, role], idx) =>
        `<span class="sec-pill" style="background:${ROLE_COLORS[role]}" title="${idx + 1}. ${esc(secTitle)} (${esc(t.roles[role])})">${role}</span>`
      ).join("");
      html += `<tr>` +
        `<td><strong><a href="${esc(m.href)}">${esc(m.id)}</a></strong> · ${esc(m.paper_label)}<br><span style="font-size:11.5px;color:var(--ink-muted)">${esc(m.short_paper_id)} · ${esc(m.venue)} ${m.year}</span></td>` +
        `<td>${esc(t.families[m.family])}</td>` +
        `<td><div class="sec-blocks">${blocks}</div></td>` +
        `<td><code style="font-family:var(--mono);font-weight:700">${esc(m.collapsed_spine)}</code></td>` +
        `<td><code style="font-family:var(--mono)">${m.distance_to_OLMFDC.toFixed(2)}</code></td>` +
        `<td style="font-size:12px;color:var(--ink-sec)">${esc(m.nearest.slice(0, 4).join(", "))}${m.nearest.length > 4 ? "…" : ""}</td>` +
        `<td><button type="button" class="inspect-btn" data-inspect="${esc(m.short_paper_id)}">${esc(t.inspect)}</button></td>` +
        `</tr>`;
    }
    html += `</tbody></table></div>`;
    root.innerHTML = html;
    bindMatcherInput();
  }

  function bindMatcherInput() {
    const ta = document.getElementById("outline-textarea");
    if (ta) {
      ta.addEventListener("input", e => {
        state.outlineInput = e.target.value;
        const pos = ta.selectionStart;
        render();
        const ta2 = document.getElementById("outline-textarea");
        if (ta2) { ta2.focus(); ta2.setSelectionRange(pos, pos); }
      });
    }
    const sb = document.getElementById("btn-sample-outline");
    if (sb) {
      sb.addEventListener("click", () => {
        state.outlineInput = "\\firstsection{Introduction}\n\\section{Related Work}\n\\section{Method}\n\\section{Design Patterns}\n\\section{Designing with the Patterns}\n\\section{Discussion}\n\\section{Conclusion}";
        render();
      });
    }
  }

  function renderIntros(root, papers, t) {
    let html = `<div class="subfilter-box"><span class="bar-label">${esc(t.moveFilterHint)}</span>` +
      Object.entries(t.moves).map(([code, lbl]) => {
        const on = state.reqMoves.has(code);
        return `<button type="button" class="chip ${on ? "active" : ""}" data-req-move="${code}">` +
               `<span class="dot" style="background:${MOVE_COLORS[code]}"></span><code>${code}</code> ${esc(lbl)}</button>`;
      }).join("") +
      `<select id="f-intro-group" style="width:auto;margin-left:auto">` +
      Object.entries(t.groups).map(([gk, gl]) => `<option value="${gk}" ${state.introGroup === gk ? "selected" : ""}>${esc(gl)}</option>`).join("") +
      `</select></div>`;

    if (!papers.length) {
      root.innerHTML = html + `<div class="empty-state">${esc(t.empty)}</div>`;
      bindIntroGroup();
      return;
    }

    const bothGR = papers.filter(p => p.intro.raw.includes("G") && p.intro.raw.includes("R"));
    const gFirst = bothGR.filter(p => p.intro.raw.indexOf("G") < p.intro.raw.indexOf("R"));
    const withC = papers.filter(p => p.intro.raw.includes("C"));
    const cCloses = withC.filter(p => p.intro.collapsed.replace(/O+$/, "").endsWith("C"));
    const withMF = papers.filter(p => p.intro.raw.includes("M") || p.intro.raw.includes("F"));
    const distinctSeq = new Set(papers.map(p => p.intro.collapsed)).size;

    html += `<div class="kpi-strip">` +
      `<div class="kpi-card"><div class="kpi-val">${gFirst.length}/${bothGR.length}</div><div class="kpi-lbl">${state.lang === "ko" ? "공백(G)이 응답(R)보다 먼저 등장" : "Gap (G) precedes Response (R)"}</div></div>` +
      `<div class="kpi-card"><div class="kpi-val">${cCloses.length}/${withC.length}</div><div class="kpi-lbl">${state.lang === "ko" ? "기여 진술(C)이 도입부를 닫음" : "Contribution (C) closes intro"}</div></div>` +
      `<div class="kpi-card"><div class="kpi-val">${Math.round(100 * withMF.length / papers.length)}% (${withMF.length}/${papers.length})</div><div class="kpi-lbl">${state.lang === "ko" ? "방법(M) 또는 결과(F) 예고 포함" : "Previews Method (M) or Findings (F)"}</div></div>` +
      `<div class="kpi-card"><div class="kpi-val">${distinctSeq}/${papers.length}</div><div class="kpi-lbl">${state.lang === "ko" ? "서로 다른 축약 Move 순서" : "Distinct collapsed move orders"}</div></div>` +
      `</div><div class="intro-list">`;

    for (const p of papers) {
      const pills = p.intro.collapsed.split("").map(mv =>
        `<span class="move-pill" style="background:${MOVE_COLORS[mv]}" title="${mv}: ${esc(t.moves[mv])}">${mv}</span>`
      ).join(`<span class="flow-arrow">→</span>`);
      html += `<article class="intro-card">` +
        `<div style="display:flex;justify-content:space-between;align-items:center;gap:6px">` +
        `<strong><a href="${esc(p.note_href)}">${esc(p.short_id)}</a> · ${esc(p.venue)} ${p.year}</strong>` +
        `<span class="chip" style="cursor:default;padding:2px 8px"><span class="dot" style="background:${ROUTE_COLORS[p.route]}"></span>${esc(t.routes[p.route])}</span></div>` +
        `<div style="font-family:var(--serif);font-weight:700;font-size:14.5px">${esc(p.title)}</div>` +
        `<div class="move-seq">${pills}</div>` +
        `<div style="display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:var(--ink-muted)">` +
        `<span>raw: <code>${esc(p.intro.raw)}</code> · src: ${esc(p.intro.source)}</span>` +
        `<button type="button" class="inspect-btn" data-inspect="${esc(p.short_id)}">${esc(t.inspect)}</button></div>` +
        `</article>`;
    }
    html += `</div>`;
    root.innerHTML = html;
    bindIntroGroup();
  }

  function bindIntroGroup() {
    const sel = document.getElementById("f-intro-group");
    if (sel) sel.addEventListener("change", e => { state.introGroup = e.target.value; render(); });
  }

  function renderNotes(root, papers, t) {
    if (!papers.length) {
      root.innerHTML = `<div class="empty-state">${esc(t.empty)}</div>`;
      return;
    }
    let html = `<div class="notes-grid">`;
    for (const p of papers) {
      const decHtml = p.decisions.slice(0, 2).map(d => `<li>${esc(d)}</li>`).join("");
      let profHtml = "";
      if (p.profile) {
        const segs = DATA.profile_roles.map(r => {
          const pct = p.profile.shares[r] || 0;
          return pct > 0 ? `<span style="width:${pct}%;background:${PROFILE_ROLE_COLORS[r]}" title="${esc(r)}: ${pct}%"></span>` : "";
        }).join("");
        profHtml = `<div style="font-size:11px;color:var(--ink-muted)">${esc(p.profile.protocol)} · ${p.profile.tokens.toLocaleString()} tok (non-pooled)</div>` +
                   `<div class="profile-bar">${segs}</div>`;
      }
      html += `<article class="note-card">` +
        `<div class="note-top">` +
        `<span class="id-tag">${esc(p.short_id)} · ${esc(p.venue)} ${p.year}</span>` +
        `<div style="display:flex;gap:4px;flex-wrap:wrap">` +
        `<span class="badge" style="background:${ROUTE_COLORS[p.route]};color:#fff">${esc(t.routes[p.route])}</span>` +
        (p.s_map ? `<a class="badge badge-smap" href="${esc(p.s_map_href)}">${esc(p.s_map)}</a>` : "") +
        (p.award_verified ? `<span class="badge badge-award">${esc(p.award_status)}</span>` : "") +
        (p.cited_count === 0 ? `<span class="badge badge-uncited">${state.lang === "ko" ? "스킬 미인용" : "uncited"}</span>` : "") +
        `</div></div>` +
        `<h3 class="note-title">${esc(p.title)}</h3>` +
        `<div class="note-authors">${esc(p.authors.slice(0, 5).join(", "))}${p.authors.length > 5 ? " et al." : ""} · <em>${esc(p.knowledge_object)}</em></div>` +
        (p.arch_summary ? `<p class="note-summary">${esc(p.arch_summary)}</p>` : "") +
        (decHtml ? `<ul class="note-decisions">${decHtml}</ul>` : "") +
        profHtml +
        `<div class="note-footer">` +
        `<div style="display:flex;gap:10px"><a href="${esc(p.note_href)}">${state.lang === "ko" ? "분석 노트" : "Note"}</a>` +
        (p.doi ? `<a href="https://doi.org/${esc(p.doi)}" target="_blank" rel="noopener">DOI</a>` : "") +
        `</div>` +
        `<button type="button" class="inspect-btn" data-inspect="${esc(p.short_id)}">${esc(t.inspect)}</button>` +
        `</div></article>`;
    }
    html += `</div>`;
    root.innerHTML = html;
  }

  function openInspector(shortId) {
    const p = paperByShort[shortId];
    if (!p) return;
    const t = I18N[state.lang];
    const sm = p.s_map ? mapById[p.s_map] : null;
    let html = `<button type="button" class="modal-close" id="modal-close-btn">✕</button>` +
      `<div style="font-family:var(--mono);font-size:12px;color:var(--teal);font-weight:700">${esc(p.id)} · ${esc(p.venue)} ${p.year} · ${esc(t.routes[p.route])}</div>` +
      `<h2 style="font-family:var(--serif);margin:6px 0 6px">${esc(p.title)}</h2>` +
      `<div style="font-size:13px;color:var(--ink-muted);margin-bottom:12px">${esc(p.authors.join(", "))}</div>` +
      `<p style="font-size:13.5px"><strong>Knowledge object:</strong> ${esc(p.knowledge_object)}<br>` +
      `<strong>Method:</strong> ${esc(p.method)}<br>` +
      `<strong>Selection rationale:</strong> ${esc(p.selection_reason)}<br>` +
      `<strong>Award record:</strong> ${esc(p.award_status)} · <strong>Skill files citing:</strong> ${p.cited_count ? esc(p.cited_files.join(", ")) : "none"}</p>`;

    if (sm) {
      const flowNodes = sm.flow_nodes.map(n => `<span class="flow-node" style="background:${ROLE_COLORS[n[2]]}"><code>${n[2]}</code>${esc(state.lang === "ko" ? n[1] : n[0])}</span>`).join(` <span class="flow-arrow">→</span> `);
      const secList = sm.sections.map(([st, r], idx) => `<li><code>[${r}]</code> ${idx + 1}. ${esc(st)}</li>`).join("");
      html += `<hr style="border:0;border-top:1px solid var(--line);margin:14px 0">` +
        `<h3 style="font-family:var(--serif);font-size:16px;margin:0 0 8px">${esc(sm.id)} Structure Map &amp; Flow (<code>${esc(sm.collapsed_spine)}</code>)</h3>` +
        `<div class="flow-chain" style="margin-bottom:10px">${flowNodes}</div>` +
        `<ul style="font-size:12.5px;columns:2;padding-left:18px;margin:0 0 8px">${secList}</ul>`;
    }

    if (p.intro) {
      const pills = p.intro.collapsed.split("").map(mv => `<span class="move-pill" style="background:${MOVE_COLORS[mv]}">${mv}: ${esc(t.moves[mv])}</span>`).join(" ");
      html += `<hr style="border:0;border-top:1px solid var(--line);margin:14px 0">` +
        `<h3 style="font-family:var(--serif);font-size:16px;margin:0 0 8px">Coded Introduction Moves (<code>${esc(p.intro.raw)}</code>)</h3>` +
        `<div class="move-seq">${pills}</div>`;
    }

    if (p.decisions.length) {
      html += `<hr style="border:0;border-top:1px solid var(--line);margin:14px 0">` +
        `<h3 style="font-family:var(--serif);font-size:16px;margin:0 0 8px">Transferable Writing Decisions</h3>` +
        `<ul style="font-size:13px;padding-left:18px">${p.decisions.map(d => `<li>${esc(d)}</li>`).join("")}</ul>`;
    }

    html += `<div style="margin-top:16px;display:flex;gap:14px;flex-wrap:wrap;font-size:13px;font-weight:700">` +
      `<a href="${esc(p.note_href)}">Open full Markdown analysis note →</a>` +
      (sm ? `<a href="${esc(sm.href)}">Open ${esc(sm.id)} four-level structure map →</a>` : "") +
      (p.doi ? `<a href="https://doi.org/${esc(p.doi)}" target="_blank" rel="noopener">Publisher DOI →</a>` : "") +
      `</div>`;

    const bd = document.getElementById("modal-backdrop");
    document.getElementById("modal-body").innerHTML = html;
    bd.classList.add("open");
    document.getElementById("modal-close-btn").addEventListener("click", () => bd.classList.remove("open"));
  }

  // Event delegation
  document.getElementById("lang-en").addEventListener("click", () => { state.lang = "en"; render(); });
  document.getElementById("lang-ko").addEventListener("click", () => { state.lang = "ko"; render(); });
  document.getElementById("f-q").addEventListener("input", e => { state.q = e.target.value; render(); });
  document.getElementById("f-venue").addEventListener("change", e => { state.venue = e.target.value; render(); });
  document.getElementById("f-family").addEventListener("change", e => { state.family = e.target.value; render(); });
  document.getElementById("f-motif").addEventListener("change", e => { state.motif = e.target.value; render(); });
  document.getElementById("btn-reset").addEventListener("click", () => {
    state.q = ""; state.route = "all"; state.venue = "all"; state.family = "all";
    state.motif = "all"; state.subset = "all"; state.reqRoles.clear();
    state.reqMoves.clear(); state.introGroup = "all";
    document.getElementById("f-q").value = "";
    render();
  });

  document.addEventListener("click", e => {
    const rBtn = e.target.closest("[data-route]");
    if (rBtn) { state.route = rBtn.dataset.route; render(); return; }
    const sBtn = e.target.closest("[data-subset]");
    if (sBtn) { state.subset = sBtn.dataset.subset; render(); return; }
    const tBtn = e.target.closest("[data-tab]");
    if (tBtn) { state.tab = tBtn.dataset.tab; render(); return; }
    const rrBtn = e.target.closest("[data-req-role]");
    if (rrBtn) {
      const c = rrBtn.dataset.reqRole;
      state.reqRoles.has(c) ? state.reqRoles.delete(c) : state.reqRoles.add(c);
      render(); return;
    }
    const rmBtn = e.target.closest("[data-req-move]");
    if (rmBtn) {
      const c = rmBtn.dataset.reqMove;
      state.reqMoves.has(c) ? state.reqMoves.delete(c) : state.reqMoves.add(c);
      render(); return;
    }
    const iBtn = e.target.closest("[data-inspect]");
    if (iBtn) { openInspector(iBtn.dataset.inspect); return; }
    if (e.target.id === "modal-backdrop") {
      document.getElementById("modal-backdrop").classList.remove("open");
    }
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") document.getElementById("modal-backdrop").classList.remove("open");
  });

  render();
})();
</script>
</body>
</html>
"""


def render_html() -> str:
    payload = build_payload()
    # Escape </script> defensively inside embedded JSON
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__ATLAS_JSON__", encoded)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check docs/atlas.html.")
    parser.add_argument("--out", type=pathlib.Path, default=OUT_HTML)
    parser.add_argument("--check", action="store_true", help="Verify docs/atlas.html matches deterministic output.")
    args = parser.parse_args()

    rendered = render_html()
    if args.check:
        if not args.out.is_file() or args.out.read_text(encoding="utf-8") != rendered:
            print(json.dumps({"status": "fail", "out": str(args.out)}), file=sys.stderr)
            return 1
        print(json.dumps({"status": "pass", "bytes": len(rendered.encode("utf-8"))}))
        return 0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(rendered, encoding="utf-8")
    rel = args.out.resolve().relative_to(ROOT) if args.out.resolve().is_relative_to(ROOT) else args.out
    print(json.dumps({"status": "wrote", "out": str(rel), "bytes": len(rendered.encode("utf-8"))}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
