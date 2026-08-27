# Contributing

Thank you for helping improve Awesome Uncertainty for LLM Agents.

## Inclusion criteria

A paper should:

- study uncertainty estimation, calibration, confidence, abstention, deferral, or reliability;
- evaluate or directly inform an LLM agent, an agent component, or a multi-step/multi-agent process;
- be publicly accessible through a stable paper or publisher link; and
- add substantive technical evidence, a benchmark, a survey, or a useful conceptual framework.

Purely general LLM-agent papers without an uncertainty or reliability contribution are out of scope. Blog posts, product announcements, and duplicate versions are normally excluded.

## Adding or correcting an entry

1. Edit `data/papers.csv`; do not edit the generated paper lists in `README.md`.
2. Use a stable URL, preferring the publisher page, DOI, OpenReview, ACL Anthology, or arXiv abstract page.
3. Apply all relevant tags, separating multiple values with `|`.
4. Run `python scripts/build_readme.py`.
5. Run `python scripts/build_readme.py --check` before submitting.

For a new paper, briefly explain in the pull request why it belongs and which taxonomy labels apply. For a classification change, cite the part of the paper supporting the new label.

## Style

- Use the paper's official title and publication year.
- Keep metadata factual and neutral; this is a curated bibliography, not a ranking.
- Add one record per work. Prefer the published version over duplicate preprints.
- Keep entries sorted by the generator.

By contributing, you agree that your changes may be distributed under this repository's license.
