# Release import provenance

This repository was assembled from the validated Delta release candidate and
the manuscript/experiment visual bundle on 2026-11-24.

## Delta candidate

- Reported independent release commit:
  `fee18ac64f73168c055d685fef30e35447a84bf0`
- Source archive SHA-256:
  `645dde9f445b3052a0b386d4efe7aa3bec73cba4d7f6bb5771959c780af57716`
- Checkpoint handoff SHA-256:
  `d25fff056dd5801e0be500059fd1ef8728646fe3c76a20650346b9f7b65ff590`

The source tar intentionally omitted Git internals, so the reported Delta
release commit object is not part of this repository. The candidate's 117-file
checksum manifest is preserved as `docs/DELTA_CANDIDATE_SHA256SUMS`; every
listed file matched before the visual merge.

## Visual merge

The merge adds current manuscript vector figures and rendered PNG previews,
extended experiment galleries, the PDF-render helper, GitHub Actions, this
import record, and the independent Windows validation report. It replaces the
plain candidate README with a visual-first README while retaining its commands,
algorithm scope, checkpoint instructions, and limitations.

No file under `tangent_actor/`, no configuration, no bundled numerical data,
and no compact result table was modified during the visual merge.

The original scan in `PUBLIC_SCAN.json` records the license status at import. See [current licensing](LICENSE_STATUS.md) for the maintained terms.

The private full preservation archive and checkpoint binaries are not part of
ordinary Git history.
