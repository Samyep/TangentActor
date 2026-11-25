# Figure inventory and provenance

This directory contains the visual artifacts selected for the Tangent-Actor
public repository. Original experiment renders and manuscript vector PDFs are
preserved without manual edits. PNG previews for manuscript PDFs are rendered
at 220 DPI so the figures are visible directly on GitHub.

Exact internal machine paths and account-specific provenance stay in the
private release inventory; they must not be committed to the public repository.

| Directory | Contents | Release-candidate source |
|---|---|---|
| `paper/` | seven current manuscript figures in paired PDF and PNG form | Overleaf source export from `TangentActor_ICML2027_Overleaf`, downloaded 2026-11-23 |
| `pde_gallery/` | slice, value, error, and gradient visualizations | original PACE ICE experiment renders |
| `highdim/` | dimension scaling, effective-dimensionality diagnostics, and accuracy/compute | PACE ICE high-dimensional expansion results |
| `benchmark/` | consolidated whole-function benchmark panels | PACE ICE final-suite whole-function results |
| `ablation/` | actor-iteration/projection ablation in PNG and PDF | PACE ICE six-method ablation results |

Original Tangent-Actor figures in this directory, including both PDF and PNG versions, are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [attribution and reuse](../../docs/LICENSE_STATUS.md) for a credit line.

## Current manuscript mapping

| Manuscript role | Source file | GitHub preview |
|---|---|---|
| Introductory OU--GMM slice and surface | `ou_gmm_intro.pdf` | `ou_gmm_intro.png` |
| Dimension scaling and solution slices | `figure1_dimension_scaling_and_slices.pdf` | `figure1_dimension_scaling_and_slices.png` |
| Bias--variance analysis | `bias_variance3.pdf` | `bias_variance3.png` |
| Method architecture | `Tangent_Actor.pdf` | `Tangent_Actor.png` |
| Four-PDE solution landscape | `fugu.pdf` | `fugu.png` |
| Component ablation | `component_ablation.pdf` | `component_ablation.png` |
| Additional solution examples | `2x2.pdf` | `2x2.png` |

Regenerate manuscript previews with:

```bash
python scripts/render_pdf_figures.py --force
```

## Release rules

1. Keep the original-resolution artifact immutable.
2. Record the generator script, input manifest, commit, and environment before
   claiming that a figure is reproducible from the public repository.
3. Cross-check every plotted number against the frozen machine-readable result
   manifest and the final manuscript version.
4. Put web-size copies in a separate directory; never overwrite the paper
   artifact.
5. Do not publish a figure whose legend, pending marker, or provenance has not
   passed the release audit.

