# Historical compact evidence

These are preserved experiment summaries, not results from the release smoke runs. Numeric metrics and missing-cell indicators are retained. Public text uses logical origin locators instead of machine-specific absolute paths. `manifest.json` gives source revisions, bytes, transformations and SHA-256; file-level provenance also appears in `docs/SOURCE_PROVENANCE.md`.

`suite_FROZEN_PROTOCOL.json` records the seven main PDEs, dimension ranges, single primary training seed, source revisions and reference-free selection policy. `suite_WHOLE_FUNCTION_RESULTS.csv`, `suite_MAIN_RESULTS.csv`, `suite_DIMENSION_SCALING.csv` and `suite_ABLATION_RESULTS.csv` preserve compact main and scaling tables. The accompanying aggregation/execution JSON files retain incomplete-cell accounting and warnings.

`component_*.csv` and `COMPONENT_ABLATION_REPORT.md` preserve component, iteration and MCV-only ablations, including negative results. `WHOLE_FUNCTION_FINAL_REPORT.md` is the historical summary, not a declaration that every possible method/dimension cell completed. `HIGHDIM_SNAPSHOT_REPORT.md` and `highdim_*.json` preserve the B6/Dense-Fourier expansion snapshot and frozen parameters; the snapshot has no complete formal expansion result. No missing result is filled in with smoke numbers.

Four PDF figures are original byte copies: whole-function accuracy comparison, dimension scaling, component ablation and actor iteration ablation. They are historical views of the corresponding source snapshot. This packaging task does not revalidate the full scientific claims or redraw plots from a different result revision.

Original hashes and revision checks are retained privately. Source commits identify code snapshots for generated, untracked artifacts where no embedded experiment revision is available. Declared protocol hashes inside historical JSON retain their original meaning; use the release SHA-256 manifests to verify these public files.
