# Scope of the standalone runner

This release extracts complete source modules or named definitions from recorded revisions. Fifteen complete-module comparisons preserve every function/class AST after import relocation; extracted high-dimensional definitions, selectors and packaging code are reported separately. This is evidence of source fidelity, not a proof of equivalent full experimental pipelines.

Retained calculations include terminal-aware parameterizations, state-dependent tangent coefficients, Euler/FK weights, pathwise differentiation, predictable MCV, source fitting and clipping, target projection, and shared-path paired evaluation. The learned low-rank variant retains full ambient inputs and a trainable output basis. No oracle reduced coordinates are introduced.

Packaging changes:

- Imports are relative and frozen small inputs are package resources. File-system and scheduler orchestration is replaced by an explicit output directory and CPU/CUDA configuration.
- `api.py`, CLI, examples, manifests and release tests are new orchestration. Portable training uses its own documented deterministic seed streams. It does not claim bitwise reproduction of historical trajectories or selected checkpoints.
- Allen–Cahn uses its native Brownian marginal for state sampling; OU/GMM uses its official marginal. The source benchmark definitions remain intact.
- The standard and joint reference-free selector scores are extracted. Their label-estimator argument supports the original component ablation's plain/MCV distinction. Standard-family dispatch is extended to the MLP-failure example. The MLP smoke uses this common selector; the original paper MLP runner used an independent fixed-label bank generated from iteration zero, so the portable MLP selection policy is not identical.
- The high-dimensional portable examples use the final iterate. Their separate original calibration/selection/controller pipeline is not reproduced. Frozen B6 parameter values and Dense-Fourier seed/draw order are preserved.
- A read-only NumPy coefficient array is copied before conversion to a PyTorch tensor; its numerical values are unchanged.
- Both source checkpoint bytes and portable conversions exist only in the handoff artifact. The portable copy restores exactly the same state dictionary.

Historical results are copied with provenance; local paths and host/account identifiers are sanitized in public text. Source-snapshot hashes and the original files are preserved privately. A commit associated with a generated artifact identifies its containing code snapshot unless an embedded experiment revision is explicitly recorded; it is not a claim that the artifact was tracked at that commit. Unknown checkpoint metadata remains unknown.

This candidate supplies the algorithms, inputs, configurations, compact evidence and working examples. It does not include third-party baseline implementations, full raw evaluation/reference arrays, all GPU runs, historical caches or cluster launchers. Larger reference NPZ and every checkpoint are retained externally with hashes. The high-dimensional snapshot report explicitly records incomplete formal expansion results. No new scientific accuracy claim follows from the release smoke tests.
