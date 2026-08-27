#!/usr/bin/env python3
"""Build the Awesome List from the survey's structured corpus.

The README, its badges, and its figures are all generated here so that the page
layout and the corpus never drift apart. Run from the companion repository root:

    python scripts/build_readme.py

To refresh the local dataset from a sibling checkout of the survey:

    python scripts/build_readme.py --sync-from-survey ..
"""

from __future__ import annotations

import argparse
import csv
import io
import re
from collections import Counter, defaultdict
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "papers.csv"
ASSETS = ROOT / "assets"
BADGE_DIR = ASSETS / "badges"
FIGURE_DIR = ASSETS / "figures"

FONT = "system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif"
SERIF = "Iowan Old Style, Palatino Linotype, Palatino, Georgia, Times New Roman, serif"

# ---------------------------------------------------------------------------
# Taxonomy
# ---------------------------------------------------------------------------

STAGE_ORDER = [
    "single-turn",
    "planning/tool",
    "retrieval/memory",
    "reasoning/trajectory",
    "multi-agent",
    "agent-general",
]

STAGE_LABELS = {
    "single-turn": "Single-Turn Foundations",
    "planning/tool": "Planning and Tool Use",
    "retrieval/memory": "Retrieval and Memory",
    "reasoning/trajectory": "Multi-Step Reasoning and Trajectories",
    "multi-agent": "Multi-Agent Coordination",
    "agent-general": "Agent-General Methods and Surveys",
}

STAGE_DESCRIPTIONS = {
    "single-turn": "Upstream estimators and calibration methods that agentic systems inherit.",
    "planning/tool": "Uncertainty for planning, action selection, external tools, APIs, and environments.",
    "retrieval/memory": "Reliability signals for retrieval-augmented generation and agent memory.",
    "reasoning/trajectory": "Step-wise uncertainty, propagation, and whole-trajectory reliability.",
    "multi-agent": "Uncertainty created, communicated, or aggregated across interacting agents.",
    "agent-general": "Work spanning several stages or treating the agentic system as a whole.",
}

# Two-line labels used inside the pipeline figure.
STAGE_SHORT = {
    "single-turn": ("Single-Turn", "Foundations"),
    "planning/tool": ("Planning &", "Tool Use"),
    "retrieval/memory": ("Retrieval &", "Memory"),
    "reasoning/trajectory": ("Reasoning &", "Trajectory"),
    "multi-agent": ("Multi-Agent", "Coordination"),
    "agent-general": ("Agent-General", "Methods"),
}

STAGE_FOCUS = {
    "single-turn": "Estimators and calibration the agent inherits",
    "planning/tool": "Action choice, tool calls, environment feedback",
    "retrieval/memory": "Evidence quality, retrieval, and agent memory",
    "reasoning/trajectory": "Step-wise signals and error propagation",
    "multi-agent": "Debate, consensus, and correlated errors",
    "agent-general": "Cross-stage and system-level work",
}

RAW_STAGE_TO_GROUP = {
    "single-turn": "single-turn",
    "planning": "planning/tool",
    "tool-use": "planning/tool",
    "retrieval": "retrieval/memory",
    "memory": "retrieval/memory",
    "multi-step reasoning": "reasoning/trajectory",
    "multi-agent": "multi-agent",
    "agent-general": "agent-general",
}

FAMILY_ORDER = [
    "token-probability",
    "sampling/consistency",
    "verbalized",
    "conformal",
    "bayesian/ensemble",
    "calibration-evaluated",
    "recalibration",
    "propagation/trajectory",
    "abstention/deferral",
    "distillation",
    "other",
]

FAMILY_LABELS = {
    "token-probability": "Token Probability",
    "sampling/consistency": "Sampling and Consistency",
    "verbalized": "Verbalized Confidence",
    "conformal": "Conformal Prediction",
    "bayesian/ensemble": "Bayesian and Ensemble Methods",
    "calibration-evaluated": "Calibration-Evaluated Methods",
    "recalibration": "Recalibration",
    "propagation/trajectory": "Propagation and Trajectory Methods",
    "abstention/deferral": "Abstention and Deferral",
    "distillation": "Training and Distillation",
    "other": "Systems, Analyses, Benchmarks, and Other Work",
}

SOURCE_ORDER = [
    "aleatoric",
    "epistemic",
    "tool/environment",
    "accumulated",
    "inter-agent",
    "unspecified",
]

# ---------------------------------------------------------------------------
# Theme
# ---------------------------------------------------------------------------

THEMES = {
    "light": {
        "ink": "#1f2328",
        "muted": "#57606a",
        "faint": "#8c959f",
        "rule": "#d0d7de",
        "hairline": "#e4e8ed",
        "bar": "#59636e",
    },
    "dark": {
        "ink": "#f0f6fc",
        "muted": "#9198a1",
        "faint": "#6e7781",
        "rule": "#30363d",
        "hairline": "#21262d",
        "bar": "#8b949e",
    },
}

THEME_NAMES = ("light", "dark")

_NARROW = set("iljItf.,:;'|!()[]{}-` ")
_WIDE = set("mwMW@%")

SUPERSCRIPTS = {"0": "\u2070", "1": "\u00b9", "2": "\u00b2", "3": "\u00b3", "4": "\u2074"}


def text_width(text: str, size: float, weight: float = 1.0) -> float:
    """Estimate rendered width; good enough to centre labels and size pills."""
    total = 0.0
    for char in text:
        if char in _NARROW:
            total += 0.32
        elif char in _WIDE:
            total += 0.86
        elif char.isupper() or char.isdigit():
            total += 0.61
        else:
            total += 0.53
    return total * size * weight


# ---------------------------------------------------------------------------
# Parsing helpers
# ---------------------------------------------------------------------------


def split_tags(value: str) -> list[str]:
    return [part.strip() for part in value.split("|") if part.strip()]


def stage_groups(row: dict[str, str]) -> list[str]:
    return list(
        dict.fromkeys(
            RAW_STAGE_TO_GROUP[stage] for stage in split_tags(row["pipeline_stage"])
        )
    )


def slug(text: str) -> str:
    text = text.lower().replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def clean_latex(text: str) -> str:
    replacements = {
        r"\&": "&",
        r"\%": "%",
        r"\_": "_",
        r"\'e": "\u00e9",
        r"\'{e}": "\u00e9",
        r"\'{a}": "\u00e1",
        r"\'{i}": "\u00ed",
        r"\'{o}": "\u00f3",
        r"\'{u}": "\u00fa",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r"\\[a-zA-Z]+\s*", "", text)
    text = re.sub(r"\$\^\{?([0-9])\}?\$", lambda m: SUPERSCRIPTS[m.group(1)], text)
    text = text.replace("$", "")
    text = text.replace(" -- ", " \u2014 ")
    return text.replace("{", "").replace("}", "").strip()


VENUE_RULES = [
    (r"^arxiv preprint", "arXiv"),
    (r"annual meeting of the association for computational linguistics", "ACL"),
    (r"^findings of the association for computational linguistics", "Findings of ACL"),
    (r"empirical methods in natural language processing", "EMNLP"),
    (r"european chapter of the association for computational linguistics", "EACL"),
    (r"north american chapter of the association for computational linguistics", "NAACL"),
    (r"^transactions of the association for computational linguistics", "TACL"),
    (r"^advances in neural information processing systems", "NeurIPS"),
    (r"international conference on learning representations", "ICLR"),
    (r"international conference on machine learning", "ICML"),
    (r"^acm computing surveys", "ACM Computing Surveys"),
    (r"knowledge discovery and data mining", "KDD"),
    (r"pacific-asia conference on knowledge discovery", "PAKDD"),
    (r"web search and data mining", "WSDM"),
    (r"acm web conference", "The Web Conference"),
    (r"european conference on information retrieval", "ECIR"),
    (r"innovative concepts and theories in information retrieval", "ICTIR"),
    (r"conference on information and knowledge management", "CIKM"),
    (r"automated software engineering", "ASE"),
    (r"international conference on software engineering", "ICSE"),
    (r"advancement of artificial intelligence", "AAAI"),
    (r"international joint conference on artificial intelligence", "IJCAI"),
]


def short_venue(venue: str) -> str:
    """Compress long proceedings titles to the acronym readers scan for."""
    venue = clean_latex(venue)
    if not venue:
        return ""
    lowered = venue.lower()
    for pattern, label in VENUE_RULES:
        if re.search(pattern, lowered):
            return label
    acronym = re.search(r"\(([A-Z][A-Za-z0-9\-]{1,9})\)\s*$", venue)
    if acronym:
        return acronym.group(1)
    venue = re.sub(r"^Proceedings of (the )?", "", venue)
    venue = re.sub(r"^\d{4}\s+", "", venue)
    venue = re.sub(r"^\d+(st|nd|rd|th)\s+", "", venue)
    venue = re.sub(r"\s*\(Volume[^)]*\)\s*$", "", venue)
    return venue.strip(" .,")


def display_authors(raw: str) -> str:
    authors = [clean_latex(a.strip()) for a in re.split(r"\s+and\s+", raw) if a.strip()]
    if not authors:
        return ""
    if len(authors) == 1:
        return authors[0]
    if len(authors) == 2:
        return f"{authors[0]} and {authors[1]}"
    return f"{authors[0]} et al."


def preferred_url(row: dict[str, str]) -> str:
    url = row.get("url", "").strip()
    if url:
        return url.replace("http://", "https://", 1)
    doi = row.get("doi", "").strip()
    if doi:
        return f"https://doi.org/{doi}"
    arxiv = row.get("arxiv", "").strip()
    if arxiv:
        return f"https://arxiv.org/abs/{arxiv}"
    return ""


# ---------------------------------------------------------------------------
# SVG primitives
# ---------------------------------------------------------------------------


def svg_document(width: float, height: float, title: str, body: list[str]) -> str:
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}" height="{height:g}" '
        f'viewBox="0 0 {width:g} {height:g}" role="img" aria-label="{escape(title)}" '
        f'font-family="{FONT}">'
    )
    return "\n".join([head, f"  <title>{escape(title)}</title>", *body, "</svg>", ""])


def svg_text(
    x: float,
    y: float,
    value: str,
    size: float = 12,
    fill: str = "#000000",
    weight: int = 400,
    anchor: str = "start",
    spacing: float | None = None,
    opacity: float | None = None,
    font: str | None = None,
) -> str:
    extra = ""
    if font:
        extra += f' font-family="{font}"'
    if spacing is not None:
        extra += f' letter-spacing="{spacing:g}"'
    if opacity is not None:
        extra += f' opacity="{opacity:g}"'
    return (
        f'  <text x="{x:.1f}" y="{y:.1f}" font-size="{size:g}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(value)}</text>'
    )


def svg_rect(
    x: float,
    y: float,
    width: float,
    height: float,
    fill: str,
    rx: float = 0,
    stroke: str | None = None,
    opacity: float | None = None,
    stroke_opacity: float | None = None,
) -> str:
    extra = ""
    if stroke:
        extra += f' stroke="{stroke}"'
    if stroke_opacity is not None:
        extra += f' stroke-opacity="{stroke_opacity:g}"'
    if opacity is not None:
        extra += f' fill-opacity="{opacity:g}"'
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
        f'rx="{rx:g}" fill="{fill}"{extra}/>'
    )


def write_figure(name: str, theme_name: str, content: str) -> None:
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURE_DIR / f"{name}-{theme_name}.svg"
    path.write_text(content, encoding="utf-8", newline="\n")


def rule(t: dict, x: float, y: float, width: float, color: str | None = None) -> str:
    return svg_rect(x, y, width, 1, color or t["rule"])


def figure_heading(t: dict, x: float, y: float, width: float, title: str, note: str) -> list[str]:
    """Spaced small-caps title over a hairline, the way a printed figure labels itself."""
    return [
        svg_text(x, y, title.upper(), size=11, fill=t["ink"], weight=600, spacing=1.6),
        svg_text(x + width, y, note, size=10.5, fill=t["faint"], anchor="end"),
        rule(t, x, y + 11, width),
    ]


# ---------------------------------------------------------------------------
# Badges
# ---------------------------------------------------------------------------


def write_badge(filename: str, label: str, message: str, color: str) -> None:
    """Write a small dependency-free badge that renders in offline previews."""
    left = max(42, 7 * len(label) + 12)
    right = max(36, 7 * len(message) + 12)
    width = left + right
    label_x = left / 2
    message_x = left + right / 2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="20" role="img" aria-label="{escape(label)}: {escape(message)}">
  <title>{escape(label)}: {escape(message)}</title>
  <linearGradient id="s" x2="0" y2="100%"><stop offset="0" stop-color="#bbb" stop-opacity=".1"/><stop offset="1" stop-opacity=".1"/></linearGradient>
  <clipPath id="r"><rect width="{width}" height="20" rx="3" fill="#fff"/></clipPath>
  <g clip-path="url(#r)"><rect width="{left}" height="20" fill="#374151"/><rect x="{left}" width="{right}" height="20" fill="#{color}"/><rect width="{width}" height="20" fill="url(#s)"/></g>
  <g fill="#fff" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">
    <text x="{label_x}" y="15" fill="#010101" fill-opacity=".3">{escape(label)}</text><text x="{label_x}" y="14">{escape(label)}</text>
    <text x="{message_x}" y="15" fill="#010101" fill-opacity=".3">{escape(message)}</text><text x="{message_x}" y="14">{escape(message)}</text>
  </g>
</svg>
'''
    BADGE_DIR.mkdir(parents=True, exist_ok=True)
    (BADGE_DIR / filename).write_text(svg, encoding="utf-8", newline="\n")


def build_badges(paper_count: int, survey_count: int, first_year: int, last_year: int) -> None:
    badges = [
        ("papers.svg", "Papers", str(paper_count), "2563eb"),
        ("surveys.svg", "Surveys", str(survey_count), "7c3aed"),
        ("coverage.svg", "Coverage", f"{first_year}-{last_year}", "0891b2"),
        ("license.svg", "License", "MIT", "84cc16"),
        ("generated.svg", "README", "Auto-generated", "f97316"),
        ("prs.svg", "PRs", "Welcome", "ec4899"),
        ("uq.svg", "Uncertainty", "Quantification", "f97316"),
        ("agents.svg", "LLM", "Agents", "2563eb"),
        ("calibration.svg", "Confidence", "Calibration", "0d9488"),
        ("abstention.svg", "Abstention", "and Deferral", "d97706"),
        ("multiagent.svg", "Multi-Agent", "Coordination", "7c3aed"),
    ]
    for args in badges:
        write_badge(*args)
    keep = {name for name, *_ in badges}
    for stale in BADGE_DIR.glob("*.svg"):
        if stale.name not in keep:
            stale.unlink()


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------


def banner_figure(
    theme_name: str, papers: int, surveys: int, first_year: int, last_year: int, stages: int
) -> str:
    """A title block rather than a hero: serif title, hairline, one line of figures."""
    t = THEMES[theme_name]
    width, height = 1000, 196
    middle = width / 2

    body = [
        svg_text(
            middle,
            40,
            "AWESOME LIST · SURVEY COMPANION",
            size=10.5,
            fill=t["faint"],
            anchor="middle",
            spacing=3.0,
        ),
        svg_text(
            middle, 92, "Uncertainty for LLM Agents", size=40, fill=t["ink"], anchor="middle", font=SERIF
        ),
        svg_text(
            middle,
            122,
            "Quantification · Calibration · Abstention · Reliability",
            size=14.5,
            fill=t["muted"],
            anchor="middle",
        ),
        rule(t, middle - 150, 146, 300),
    ]

    size, gap = 12.5, 5.0
    stats = [
        (str(papers), "papers"),
        (str(surveys), "surveys"),
        (f"{first_year}–{last_year}", "coverage"),
        (str(stages), "pipeline stages"),
    ]
    measured = [
        (value, label, text_width(value, size, 1.06), text_width(label, size)) for value, label in stats
    ]
    separator = text_width("·", size) + 24
    total = sum(value_w + gap + label_w for *_, value_w, label_w in measured) + separator * (len(measured) - 1)

    x = middle - total / 2
    for index, (value, label, value_w, label_w) in enumerate(measured):
        body.append(svg_text(x, 176, value, size=size, fill=t["ink"], weight=700))
        body.append(svg_text(x + value_w + gap, 176, label, size=size, fill=t["muted"]))
        x += value_w + gap + label_w
        if index < len(measured) - 1:
            body.append(
                svg_text(x + separator / 2, 176, "·", size=size, fill=t["faint"], anchor="middle")
            )
            x += separator

    return svg_document(width, height, "Awesome Uncertainty for LLM Agents", body)


def pipeline_figure(theme_name: str, stage_counts: Counter) -> str:
    t = THEMES[theme_name]
    width, height = 1000, 196
    flow = [stage for stage in STAGE_ORDER if stage != "agent-general"]
    column = 960 / len(flow)

    body = figure_heading(
        t, 20, 26, 960, "Where uncertainty enters the agent pipeline", "multi-label counts"
    )
    for index, stage in enumerate(flow):
        center = 20 + column * (index + 0.5)
        first, second = STAGE_SHORT[stage]
        body += [
            svg_text(
                center, 94, str(stage_counts[stage]), size=30, fill=t["ink"], anchor="middle", font=SERIF
            ),
            svg_text(center, 118, first, size=11.5, fill=t["muted"], anchor="middle"),
            svg_text(center, 134, second, size=11.5, fill=t["muted"], anchor="middle"),
        ]
        if index:
            edge = 20 + column * index
            body += [
                svg_rect(edge - 10, 84, 13, 1, t["rule"]),
                f'  <path d="M {edge + 2:.1f} 80.5 L {edge + 8:.1f} 84.5 L {edge + 2:.1f} 88.5 Z" '
                f'fill="{t["rule"]}"/>',
            ]

    body.append(rule(t, 20, 154, 960))
    body += [
        svg_text(
            20,
            178,
            "Agent-general — methods that span stages or treat the whole system as the unit of analysis",
            size=11.5,
            fill=t["muted"],
        ),
        svg_text(
            980, 178, f"{stage_counts['agent-general']} papers", size=11.5, fill=t["ink"], anchor="end"
        ),
    ]
    return svg_document(width, height, "Pipeline stages covered by the list", body)


def build_figures(
    papers: int,
    surveys: int,
    first_year: int,
    last_year: int,
    stage_counts: Counter,
) -> None:
    stages = sum(1 for stage in STAGE_ORDER if stage_counts[stage])
    for theme_name in THEME_NAMES:
        write_figure("banner", theme_name, banner_figure(theme_name, papers, surveys, first_year, last_year, stages))
        write_figure("pipeline", theme_name, pipeline_figure(theme_name, stage_counts))
    keep = {
        f"{name}-{theme_name}.svg"
        for name in ("banner", "pipeline")
        for theme_name in THEME_NAMES
    }
    for stale in FIGURE_DIR.glob("*.svg"):
        if stale.name not in keep:
            stale.unlink()
    for stale in FIGURE_DIR.glob("*.gif"):
        stale.unlink()


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            text = raw.decode(encoding)
            return list(csv.DictReader(io.StringIO(text, newline="")))
        except UnicodeDecodeError:
            continue
    raise SystemExit(f"Could not decode {path} as UTF-8 or Windows-1252.")


def sync_from_survey(survey_root: Path) -> None:
    taxonomy_path = survey_root / "data" / "taxonomy_table.csv"
    selection_path = survey_root / "paper_filter_process" / "paper_selection.csv"
    if not taxonomy_path.exists() or not selection_path.exists():
        raise SystemExit(
            "Could not find data/taxonomy_table.csv and "
            "paper_filter_process/paper_selection.csv under the survey root."
        )

    taxonomy = read_csv_rows(taxonomy_path)
    selection = {row["bib_key"]: row for row in read_csv_rows(selection_path)}

    missing = sorted(row["bibkey"] for row in taxonomy if row["bibkey"] not in selection)
    if missing:
        raise SystemExit("Missing screening metadata for: " + ", ".join(missing))

    fields = [
        "bibkey",
        "title",
        "authors",
        "year",
        "venue",
        "url",
        "doi",
        "arxiv",
        "pipeline_stage",
        "uncertainty_source",
        "method_family",
        "survey",
        "source",
    ]
    DATA.parent.mkdir(parents=True, exist_ok=True)
    with DATA.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for tax in taxonomy:
            screened = selection[tax["bibkey"]]
            writer.writerow(
                {
                    "bibkey": tax["bibkey"],
                    "title": screened["title"],
                    "authors": screened["authors"],
                    "year": screened["year"] or tax["year"],
                    "venue": screened["venue"],
                    "url": screened["url"],
                    "doi": screened["doi"],
                    "arxiv": tax["arxiv"],
                    "pipeline_stage": tax["pipeline_stage"],
                    "uncertainty_source": tax["uncertainty_source"],
                    "method_family": tax["method_family"],
                    "survey": tax["survey"],
                    "source": tax["source"],
                }
            )


def load_papers() -> list[dict[str, str]]:
    if not DATA.exists():
        raise SystemExit("Missing data/papers.csv; run with --sync-from-survey first.")
    with DATA.open(encoding="utf-8-sig", newline="") as handle:
        papers = list(csv.DictReader(handle))
    if not papers:
        raise SystemExit("data/papers.csv is empty.")
    return papers


# ---------------------------------------------------------------------------
# README
# ---------------------------------------------------------------------------


def picture(base: str, alt: str, suffix: str = "svg") -> list[str]:
    return [
        "<picture>",
        f'  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/{base}-dark.{suffix}">',
        f'  <img alt="{alt}" src="assets/figures/{base}-light.{suffix}">',
        "</picture>",
    ]


def paper_line(row: dict[str, str]) -> str:
    title = clean_latex(row["title"])
    if title.endswith(".") and not title.endswith(".."):
        title = title[:-1]
    url = preferred_url(row)
    linked_title = f"[{title}]({url})" if url else f"**{title}**"
    survey = " `survey`" if row["survey"].strip().lower() == "true" else ""

    venue = short_venue(row["venue"])
    year = row["year"].strip()
    imprint = " ".join(part for part in [venue, year] if part)
    meta = [part for part in [display_authors(row["authors"]), imprint] if part]
    sources = [tag for tag in split_tags(row["uncertainty_source"]) if tag != "unspecified"]
    if sources:
        meta.append("uncertainty: " + ", ".join(sources))
    details = " \u00b7 ".join(meta)
    return f"- {linked_title}{survey}<br><sub>{details}</sub>"


def header_block() -> list[str]:
    nav = [
        ("Start here", "start-here"),
        ("Taxonomy", "taxonomy"),
        ("The list", "contents"),
        ("Contributing", "contributing"),
        ("Cite", "citation"),
    ]
    links = " &nbsp;\u00b7&nbsp; ".join(f'<a href="#{anchor}">{label}</a>' for label, anchor in nav)
    return [
        '<div align="center">',
        "",
        "<h1>",
        *picture("banner", "Awesome Uncertainty for LLM Agents"),
        "</h1>",
        "",
        "![Papers](assets/badges/papers.svg) "
        "![Surveys](assets/badges/surveys.svg) "
        "![Coverage](assets/badges/coverage.svg) "
        "[![License: MIT](assets/badges/license.svg)](LICENSE) "
        "[![Auto-generated](assets/badges/generated.svg)](scripts/build_readme.py) "
        "[![PRs Welcome](assets/badges/prs.svg)](CONTRIBUTING.md) "
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        "![Topic: Uncertainty Quantification](assets/badges/uq.svg) "
        "![Topic: LLM Agents](assets/badges/agents.svg) "
        "![Topic: Calibration](assets/badges/calibration.svg) "
        "![Topic: Abstention](assets/badges/abstention.svg) "
        "![Topic: Multi-Agent](assets/badges/multiagent.svg)",
        "",
        f"<b>{links}</b>",
        "",
        "</div>",
        "",
    ]


def build_readme(papers: list[dict[str, str]]) -> str:
    stage_index: dict[str, list[dict[str, str]]] = defaultdict(list)
    for paper in papers:
        for stage in stage_groups(paper) or ["agent-general"]:
            stage_index[stage].append(paper)

    family_counts = Counter(
        family for paper in papers for family in split_tags(paper["method_family"])
    )
    stage_counts = Counter(stage for paper in papers for stage in stage_groups(paper))
    source_counts = Counter(
        source for paper in papers for source in split_tags(paper["uncertainty_source"])
    )
    year_counts = Counter(int(p["year"]) for p in papers if p["year"].isdigit())
    years = sorted(year_counts)
    first_year, last_year = years[0], years[-1]
    surveys = sum(p["survey"].strip().lower() == "true" for p in papers)

    build_badges(len(papers), surveys, first_year, last_year)
    build_figures(len(papers), surveys, first_year, last_year, stage_counts)

    lines = [
        *header_block(),
        "> A curated list of research on uncertainty quantification, calibration, abstention,",
        "> and reliability for large language model agents.",
        "",
        "This repository accompanies **A Survey of Uncertainty Quantification for LLM Agents**. "
        "It organises the literature by **where** uncertainty appears in the agent pipeline, "
        "**how** it is estimated or used, and **what source** of uncertainty it addresses.",
        "",
        f"The current release contains **{len(papers)} unique papers** ({first_year}\u2013{last_year}), "
        f"including **{surveys} surveys**. A paper may appear in more than one category when the "
        "survey assigns multiple pipeline or method tags.",
        "",
        "---",
        "",
        "## Contents",
        "",
        "| Section | Focus | Papers |",
        "| :--- | :--- | ---: |",
    ]
    lines.extend(
        f"| **[{STAGE_LABELS[stage]}](#{slug(STAGE_LABELS[stage])})** "
        f"| {STAGE_FOCUS[stage]} | {stage_counts[stage]} |"
        for stage in STAGE_ORDER
        if stage_index.get(stage)
    )
    lines.extend(
        [
            "",
            "Also here: [Start Here](#start-here) \u00b7 [Taxonomy](#taxonomy) \u00b7 "
            "[Contributing](#contributing) \u00b7 [Citation](#citation)",
            "",
            "## Start Here",
            "",
            "New to the area? A useful reading path is:",
            "",
            "1. Begin with **Single-Turn Foundations** for calibration and estimator basics.",
            "2. Continue to **Planning and Tool Use** and **Retrieval and Memory** for component-level failures.",
            "3. Read **Multi-Step Reasoning and Trajectories** for propagation across long horizons.",
            "4. Finish with **Multi-Agent Coordination** for correlated errors and confidence aggregation.",
            "",
            "**Anatomy of an entry**",
            "",
            "> **Paper title** `survey`<br><sub>First Author et al. \u00b7 ACL 2026 \u00b7 "
            "uncertainty: epistemic, tool/environment</sub>",
            "",
            "Entries tagged `survey` are the quickest route to neighbouring literatures. "
            "The `uncertainty:` note reproduces the source annotation from the companion survey and is "
            "omitted where that annotation is unspecified; it does not mean that every paper uses the "
            "same formal definition.",
            "",
            "## Taxonomy",
            "",
            *picture(
                "pipeline",
                "Pipeline stages: single-turn, planning and tool use, retrieval and memory, "
                "reasoning and trajectory, multi-agent, plus agent-general work",
            ),
            "",
            "| Axis | Question | Labels |",
            "| :--- | :--- | :--- |",
            "| **Pipeline stage** | Where does uncertainty arise? | single turn \u00b7 planning/tool use \u00b7 retrieval/memory \u00b7 reasoning/trajectory \u00b7 multi-agent \u00b7 agent-general |",
            "| **Method family** | How is it estimated or used? | token probability \u00b7 sampling \u00b7 verbalised confidence \u00b7 probes \u00b7 conformal \u00b7 Bayesian/ensemble \u00b7 calibration \u00b7 propagation \u00b7 abstention \u00b7 training |",
            "| **Uncertainty source** | What is uncertain? | aleatoric \u00b7 epistemic \u00b7 tool/environment \u00b7 accumulated \u00b7 inter-agent \u00b7 unspecified |",
            "",
            "Category counts are multi-label counts and therefore need not sum to the number of unique papers.",
            "",
            "**Pipeline stage**",
            "",
        ]
    )
    lines.extend(
        f"- {STAGE_LABELS.get(stage, stage)}: {stage_counts[stage]}"
        for stage in STAGE_ORDER
        if stage_counts[stage]
    )
    lines.extend(["", "**Method family**", ""])
    lines.extend(
        f"- {FAMILY_LABELS.get(family, family)}: {family_counts[family]}"
        for family in FAMILY_ORDER
        if family_counts[family]
    )
    lines.extend(["", "**Uncertainty source**", ""])
    lines.extend(
        f"- {source}: {source_counts[source]}"
        for source in SOURCE_ORDER
        if source_counts[source]
    )
    lines.extend([""])

    for stage in STAGE_ORDER:
        stage_papers = stage_index.get(stage, [])
        if not stage_papers:
            continue
        lines.extend(
            [
                "---",
                "",
                f"## {STAGE_LABELS[stage]}",
                "",
                f"*{STAGE_DESCRIPTIONS[stage]}* — **{stage_counts[stage]}** papers.",
                "",
            ]
        )
        by_family: dict[str, list[dict[str, str]]] = defaultdict(list)
        for paper in stage_papers:
            for family in split_tags(paper["method_family"]) or ["other"]:
                by_family[family].append(paper)
        for family in FAMILY_ORDER:
            members = by_family.get(family, [])
            if not members:
                continue
            noun = "paper" if len(members) == 1 else "papers"
            lines.extend(
                [
                    f"### {FAMILY_LABELS.get(family, family)} "
                    f"<sub>&nbsp;{len(members)} {noun}</sub>",
                    "",
                ]
            )
            for paper in sorted(
                members,
                key=lambda p: (
                    int(p["year"]) if p["year"].isdigit() else 9999,
                    clean_latex(p["title"]).lower(),
                ),
            ):
                lines.append(paper_line(paper))
            lines.append("")
        lines.extend(
            ['<div align="right"><sub><a href="#contents">back to top \u2191</a></sub></div>', ""]
        )

    lines.extend(
        [
            "---",
            "",
            "## Contributing",
            "",
            "Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. "
            "New entries should be directly relevant to uncertainty in LLM agents and include a stable paper link.",
            "",
            "The list is generated from [`data/papers.csv`](data/papers.csv). Edit the dataset and run "
            "`python scripts/build_readme.py`; do not hand-edit the generated paper sections, badges, or figures.",
            "",
            "## Citation",
            "",
            "If this repository helps your work, please cite the companion survey. "
            "The final publication metadata will be added when available; see [CITATION.cff](CITATION.cff).",
            "",
            "## License",
            "",
            "The repository is released under the [MIT License](LICENSE). "
            "Paper copyrights remain with their authors and publishers.",
            "",
        ]
    )
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Validation and entry point
# ---------------------------------------------------------------------------


def validate(papers: list[dict[str, str]]) -> None:
    keys = [paper["bibkey"] for paper in papers]
    duplicates = sorted(key for key, count in Counter(keys).items() if count > 1)
    if duplicates:
        raise SystemExit("Duplicate bibkeys: " + ", ".join(duplicates))
    invalid_stages = sorted(
        {stage for paper in papers for stage in split_tags(paper["pipeline_stage"])}
        - set(RAW_STAGE_TO_GROUP)
    )
    if invalid_stages:
        raise SystemExit("Unknown pipeline stages: " + ", ".join(invalid_stages))
    invalid_families = sorted(
        {family for paper in papers for family in split_tags(paper["method_family"])}
        - set(FAMILY_ORDER)
    )
    if invalid_families:
        raise SystemExit("Unknown method families: " + ", ".join(invalid_families))
    invalid_sources = sorted(
        {source for paper in papers for source in split_tags(paper["uncertainty_source"])}
        - set(SOURCE_ORDER)
    )
    if invalid_sources:
        raise SystemExit("Unknown uncertainty sources: " + ", ".join(invalid_sources))
    missing_links = [paper["bibkey"] for paper in papers if not preferred_url(paper)]
    if missing_links:
        raise SystemExit("Papers without a URL, DOI, or arXiv ID: " + ", ".join(missing_links))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--sync-from-survey",
        type=Path,
        help="survey repository root used to refresh data/papers.csv",
    )
    parser.add_argument("--check", action="store_true", help="fail if README.md is stale")
    args = parser.parse_args()

    if args.sync_from_survey:
        sync_from_survey(args.sync_from_survey.resolve())
    papers = load_papers()
    validate(papers)
    rendered = build_readme(papers)
    readme = ROOT / "README.md"
    if args.check:
        current = readme.read_text(encoding="utf-8") if readme.exists() else ""
        if current != rendered:
            raise SystemExit("README.md is stale; run python scripts/build_readme.py")
        return
    readme.write_text(rendered, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
