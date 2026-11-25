# Executed release validation

All final checks below passed on CPU. No GPU or Slurm job was started. These tests validate implementation, data integrity, packaging and finite numerical outputs; they do not reproduce the full paper accuracy study.

## Environment

Python 3.12.9; PyTorch 2.12.0+cu130; NumPy 2.4.6; SciPy 1.17.1.
Architecture aarch64, 144 visible CPU cores; smoke and test computations use two threads. CUDA runtime in the wheel: 13.0; CUDA available: False; GPU used: False.

## Final tests

`python -m pytest -q`: **44 PASS, 0 FAIL, 0 ERROR**, 9.857 seconds including test setup. Caches were disabled and temporary outputs were isolated in a new validation directory.

| Test | Result | Seconds |
| --- | --- | ---: |
| `test_terminal_condition[hjb_log]` | PASS | 1.279 |
| `test_terminal_condition[ou_gmm]` | PASS | 0.073 |
| `test_terminal_condition[allen_cahn]` | PASS | 0.008 |
| `test_terminal_condition[joint_concave]` | PASS | 0.038 |
| `test_terminal_condition[joint_convex]` | PASS | 0.003 |
| `test_terminal_condition[nonconvex_coupled]` | PASS | 0.006 |
| `test_terminal_condition[mlp_failure]` | PASS | 0.006 |
| `test_terminal_condition[b6_fullrank]` | PASS | 0.412 |
| `test_terminal_condition[dense_fourier]` | PASS | 0.009 |
| `test_tangent_linearization_identity[hjb_log]` | PASS | 0.003 |
| `test_tangent_linearization_identity[ou_gmm]` | PASS | 0.004 |
| `test_tangent_linearization_identity[allen_cahn]` | PASS | 0.001 |
| `test_tangent_linearization_identity[joint_concave]` | PASS | 0.001 |
| `test_tangent_linearization_identity[joint_convex]` | PASS | 0.001 |
| `test_tangent_linearization_identity[nonconvex_coupled]` | PASS | 0.003 |
| `test_tangent_linearization_identity[mlp_failure]` | PASS | 0.009 |
| `test_tangent_linearization_identity[b6_fullrank]` | PASS | 0.002 |
| `test_tangent_linearization_identity[dense_fourier]` | PASS | 0.001 |
| `test_fk_mcv_finite_outputs_and_pathwise_labels[hjb_log]` | PASS | 0.023 |
| `test_fk_mcv_finite_outputs_and_pathwise_labels[joint_concave]` | PASS | 0.023 |
| `test_fk_mcv_finite_outputs_and_pathwise_labels[nonconvex_coupled]` | PASS | 0.020 |
| `test_fk_mcv_finite_outputs_and_pathwise_labels[dense_fourier]` | PASS | 0.016 |
| `test_mcv_is_paired_on_identical_brownian_paths` | PASS | 0.007 |
| `test_projection_and_learned_low_rank_keep_full_ambient_input` | PASS | 0.014 |
| `test_standard_and_unanchored_variants_are_real_distinct_models` | PASS | 0.008 |
| `test_bundled_data_and_checksums` | PASS | 0.018 |
| `test_end_to_end_labels_fit_updates_selection_save_load_evaluate[hjb_log]` | PASS | 2.532 |
| `test_end_to_end_labels_fit_updates_selection_save_load_evaluate[nonconvex_coupled]` | PASS | 0.508 |
| `test_variants_have_runnable_training_or_fixed_policy[low_rank]` | PASS | 0.165 |
| `test_variants_have_runnable_training_or_fixed_policy[no_terminal_anchor]` | PASS | 0.132 |
| `test_variants_have_runnable_training_or_fixed_policy[no_mcv]` | PASS | 0.132 |
| `test_variants_have_runnable_training_or_fixed_policy[no_updates]` | PASS | 0.028 |
| `test_variants_have_runnable_training_or_fixed_policy[standard]` | PASS | 0.100 |
| `test_every_pde_completes_one_update[hjb_log]` | PASS | 0.119 |
| `test_every_pde_completes_one_update[ou_gmm]` | PASS | 0.185 |
| `test_every_pde_completes_one_update[allen_cahn]` | PASS | 0.072 |
| `test_every_pde_completes_one_update[joint_concave]` | PASS | 0.177 |
| `test_every_pde_completes_one_update[joint_convex]` | PASS | 0.182 |
| `test_every_pde_completes_one_update[nonconvex_coupled]` | PASS | 0.223 |
| `test_every_pde_completes_one_update[mlp_failure]` | PASS | 0.132 |
| `test_every_pde_completes_one_update[b6_fullrank]` | PASS | 0.139 |
| `test_every_pde_completes_one_update[dense_fourier]` | PASS | 0.066 |
| `test_no_mcv_selector_and_primary_output_use_plain_estimator[hjb_log]` | PASS | 0.142 |
| `test_no_mcv_selector_and_primary_output_use_plain_estimator[nonconvex_coupled]` | PASS | 0.290 |

The end-to-end cases generate training/validation labels, fit and save actors, update the policy, select an iterate without a nonterminal reference, load the saved checkpoint, and evaluate plain/MCV outputs. All nine bundled PDEs complete a real update. Paired MCV testing checks common Brownian paths, antithetic pairs, means and pair variances; no-MCV tests verify that training labels, selector and primary estimator all use plain FK.

## Actual examples

| Example | Result | Process wall seconds | Output summary |
| --- | --- | ---: | --- |
| `hjb_log_smoke` | PASS | 3.968 | 2 updates; selected a0; finite=True; mean plain=1.299546834; mean MCV=1.260023507 |
| `joint_smoke` | PASS | 3.965 | 2 updates; selected a1; finite=True; mean plain=0.482245211; mean MCV=0.471753784 |
| `hjb_checkpoint` | PASS | 1.804 | restored a4; 8 states; finite=True; mean MCV=3.641932141 |
| `joint_checkpoint` | PASS | 1.842 | restored a3; 8 states; finite=True; mean MCV=0.567294926 |
| `data_verification` | PASS | 0.094 | PASS 10 bundled-data checksums |

Commands (from the candidate root, after installation):

```bash
python examples/hjb_log_smoke.py
python examples/joint_smoke.py
python examples/evaluate_checkpoint.py --checkpoint ../handoff/checkpoints/hjb_log_d50_mature_s0_a4.pt --bank test_bank_hjb_log_d50_tiny.npz
python examples/evaluate_checkpoint.py --checkpoint ../handoff/checkpoints/joint_concave_d100_k2_mature_s0_a3.pt
python scripts/verify_data.py
```

Process wall time includes interpreter/import overhead. Full traces and per-iteration training metadata are preserved privately. The HJB smoke selector retained a0; this is not reported as an accuracy improvement. Small-bank checkpoint means are diagnostics, not paper RMSE estimates.

## Independent installation

Built `tangent_actor-0.1.0rc1-py3-none-any.whl` offline, installed into a fresh isolated target, and ran an isolated interpreter outside the source checkout. Frozen OU and tiny-bank resources loaded, followed by a complete HJB label/fit/update/evaluation. **PASS**, 10.179 seconds for build, install and execution. Wheel SHA-256: `275ec840f836e8b7861c27767c93d71e4fe4da93072aa562d13cdd3a8b957c10`.

The wheel contains library code and package resources. Configurations, examples, results, source tests and reports are distributed in the source candidate. The installed check explicitly asserts that the imported module belongs to the installed target.

## Source fidelity and preserved preparation failures

All 15 whole-module comparisons passed: 66 function/class ASTs match the original after import relocation. All 39 source snapshot SHA-256 revision checks passed. Extracted selectors/high-dimensional definitions and new orchestration have their changes documented separately.

Initial validation found a missing sha256 import in an extracted selector helper and a missing parent directory for the pytest temporary root (26 passed, 7 setup errors). Both were corrected in this candidate; failed traces were preserved. A semantic audit then aligned no-MCV selection with plain labels. After the final state-sampling and packaging changes, the full 44-test suite passed again. No source experiment was modified.

## Limits

CPU packaging validation does not establish GPU compatibility across all PyTorch versions, paper-scale convergence, or reproduction of every baseline run. Numerical kernels are retained; portable seed streams, the MLP common selector and high-dimensional final-iterate policy are explicit adaptations. See [current licensing and attribution](docs/LICENSE_STATUS.md) and [the example checkpoint](artifacts/checkpoints/README.md) for the current release status.
