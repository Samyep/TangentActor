<div align="center">

# Tangent-Actor

### Learning to Linearize High-Dimensional Semilinear PDEs

**Terminal-aware tangent Feynman--Kac actors with pathwise-gradient labels and
martingale control variates.**

[Quick start](#run-on-cpu) · [Method](#method-overview) ·
[Results](#main-results) · [Gallery](#visual-solution-gallery) ·
[Verification](#verification-and-provenance)

</div>

> [!IMPORTANT]
> This is a private release candidate for the core algorithm, not the complete
> cluster-study reproduction. **LICENSE_PENDING:** no software license or
> third-party redistribution determination should be inferred until the owner
> selects and reviews a license.

![OU--Gaussian-mixture HJB solution slice, gradient field, and solution surface](assets/figures/paper/ou_gmm_intro.png)

Tangent-Actor learns state-dependent tangents of a nonlinear PDE driver. Each
tangent induces a linear PDE that can be evaluated with Feynman--Kac sampling;
the resulting value and pathwise-gradient labels refine the actor, while the
learned gradient is reused as a martingale control variate.

The standalone library includes training, checkpoint loading, paired FK/MCV
evaluation, nine PDE definitions, full-ambient and learned low-rank actors,
ablation variants, compact data, and runnable CPU examples.

## Highlights

| Evaluation | Coverage | Current manuscript headline |
|---|---:|---:|
| Whole-function RMSE | 8 PDEs, dimensions 20--400, 3 seeds | **Lowest in 39/40 settings** |
| Single-point RMSE | 20 settings | **Lowest in 20/20 settings** |
| Learned outputs | Value and gradient fields | One terminal-aware actor supplies both |
| Released evidence | Method, scaling, compute, ablations, fields, compact data | Vector figures plus GitHub previews |

## Run on CPU

Requires Python 3.11 or newer, PyTorch, NumPy, and SciPy. From this directory:

```bash
python -m pip install -e '.[test]'
python scripts/verify_data.py
python examples/hjb_log_smoke.py
python examples/joint_smoke.py
python -m pytest -q
```

The examples perform label generation, fitting, two actor updates, reference-free iterate selection, checkpoint saving, and paired evaluation. They create fresh directories under `runs/` and refuse to overwrite an existing run. Tiny training runs test the pipeline; they do not establish the accuracy reported in the paper. In the validated HJB smoke run the selector retained iteration zero after evaluating both updates.

The configuration entry point supports CPU or CUDA without a scheduler:

```bash
python -m tangent_actor --config configs/smoke_hjb_log.json --output runs/my_hjb
python -m tangent_actor --config configs/smoke_joint.json --output runs/my_joint
```

Full-budget configuration files are under `configs/`. Read [configuration scope](configs/README.md) before using them: the portable runner preserves the numerical kernels and mature budgets, but uses a documented portable random-stream namespace and is not the entire historical cluster pipeline.

## Method overview

![Tangent-Actor architecture and training pipeline](assets/figures/paper/Tangent_Actor.png)

[Vector PDF](assets/figures/paper/Tangent_Actor.pdf)

The public workflow exposes four auditable stages:

1. predict value and gradient fields with a terminal-aware actor;
2. locally linearize the nonlinear driver at the actor output;
3. solve the induced linear problem with Feynman--Kac paths and construct
   value/pathwise-gradient supervision;
4. update the actor and reuse its gradient as a predictable martingale control
   variate.

## Included algorithms

| Component | Implementation |
| --- | --- |
| Full-ambient terminal-aware value or gradient actor | `tangent_actor/ambient.py` |
| Joint value/gradient actors, standard unanchored network | `joint_models.py`, `dense_actor.py` |
| State-dependent tangent coefficients and PDE interface | `benchmarks.py`, `drivers.py`, `sine_drivers.py`, `highdim.py` |
| Linear FK rollouts and pathwise gradient labels | `feynman_kac.py`, `joint_fk.py` |
| Predictable martingale control variate and differentiated corrected payoff | `feynman_kac.py`, `joint_mcv.py` |
| Source fitting, held-out checkpoint selection, actor iteration | `feynman_kac.py`, `joint_training.py`, `dense_training.py`, `api.py` |
| Paired plain FK/MCV means and antithetic-pair variances | `feynman_kac.py`, `joint_evaluation.py` |
| Learned low-rank gradient output with full ambient input | `low_rank.py` |
| No terminal anchor, no MCV, no actor updates, standard-network ablations | `ablation_models.py`, `ablation_fitters.py`, `api.py` |

The low-rank actor learns its output basis. It does not receive the known benchmark active subspace. The source value-label projection and gradient constraints are retained; the Dense-Fourier actor remains unbounded as in the high-dimensional source implementation. `no_mcv` uses plain labels for both fitting and iterate selection, and identifies plain FK as its primary evaluation output; both paired estimates remain available as diagnostics.

PDEs: HJB-Log, OU/GMM HJB, Allen–Cahn, jointly concave and jointly convex value/gradient equations, coupled nonconvex sine–quadratic, the MLP-failure example, B6 full-rank HJB, and Dense-Fourier. The main seven-PDE definitions are in [BENCHMARK_DEFINITIONS.md](docs/BENCHMARK_DEFINITIONS.md). Interfaces and extension examples are in [ALGORITHM_AND_INTERFACES.md](docs/ALGORITHM_AND_INTERFACES.md).

## Main results

### High-dimensional accuracy and slice recovery

![Relative RMSE scaling and solution slices from 50 to 400 dimensions](assets/figures/paper/figure1_dimension_scaling_and_slices.png)

[Vector PDF](assets/figures/paper/figure1_dimension_scaling_and_slices.pdf)

### Bias and variance

![Bias-squared, variance, and mean-squared-error comparison on two 100-dimensional PDEs](assets/figures/paper/bias_variance3.png)

[Vector PDF](assets/figures/paper/bias_variance3.pdf)

### Whole-field solution quality

The landscape below places the reference field, Tangent-Actor, three
baselines, and both value and gradient discrepancies side by side for four
representative PDEs.

![Four-PDE comparison of reference fields, Tangent-Actor, baselines, value errors, and gradient errors](assets/figures/paper/fugu.png)

[Vector PDF](assets/figures/paper/fugu.pdf)

### Component ablation

![Absolute RMSE and relative component effects across four PDEs](assets/figures/paper/component_ablation.png)

[Vector PDF](assets/figures/paper/component_ablation.pdf)

## Visual solution gallery

Vector originals are retained for manuscript figures; PNG previews make every
result visible directly on GitHub. See the [figure inventory](assets/figures/README.md)
for formats and provenance.

<details open>
<summary><strong>Additional manuscript solution examples</strong></summary>

![Solution slices and surfaces for a nonseparable coupled PDE and a multimodal Fourier HJB](assets/figures/paper/2x2.png)

[Vector PDF](assets/figures/paper/2x2.pdf)

</details>

<details open>
<summary><strong>Four-PDE value and gradient overview</strong></summary>

![Tangent-Actor solution and gradient gallery across four high-dimensional PDEs](assets/figures/pde_gallery/all_four_pdes_overview_4x5.png)

</details>

<details>
<summary><strong>Individual high-dimensional PDE panels</strong></summary>

![Jointly concave 400-dimensional PDE](assets/figures/pde_gallery/joint_concave_400d_2x3.png)

![Nonconvex--nonconcave 100-dimensional PDE](assets/figures/pde_gallery/nonconvex_nonconcave_100d_2x3.png)

![Nonseparable 100-dimensional PDE](assets/figures/pde_gallery/nonseparable_100d_2x3.png)

![OU--GMM HJB 100-dimensional PDE](assets/figures/pde_gallery/ou_gmm_hjb_100d_2x3.png)

![Multimodal HJB 100-dimensional PDE](assets/figures/pde_gallery/multimodal_hjb_100d_2x3.png)

</details>

<details>
<summary><strong>Dimension scaling, effective dimensionality, and compute</strong></summary>

![Dimension scaling of Tangent-Actor and baselines](assets/figures/highdim/figure_a_dimension_scaling.png)

![Effective dimensionality and nonlinearity diagnostics](assets/figures/highdim/figure_b_high_effective_dimensionality.png)

![Accuracy-compute comparison](assets/figures/highdim/figure_c_accuracy_compute.png)

</details>

<details>
<summary><strong>Whole-function benchmark panels</strong></summary>

![Whole-function accuracy comparison](assets/figures/benchmark/whole_function_accuracy_comparison.png)

![Whole-function dimension scaling](assets/figures/benchmark/whole_function_dimension_scaling.png)

![Whole-function accuracy versus compute](assets/figures/benchmark/whole_function_accuracy_compute.png)

</details>

<details>
<summary><strong>Alternate montages and actor-projection ablation</strong></summary>

![Four-PDE 4 by 4 overview](assets/figures/pde_gallery/all_four_pdes_overview_4x4.png)

![Four-PDE full montage](assets/figures/pde_gallery/all_four_pdes_full_montage.png)

![Three-PDE overview](assets/figures/pde_gallery/all_three_pdes_overview_3x4.png)

![Three-PDE full montage](assets/figures/pde_gallery/all_three_pdes_full_montage.png)

![One-improvement actor rank-k projection ablation](assets/figures/ablation/actor_iteration_projection_ablation.png)

[Vector PDF](assets/figures/ablation/actor_iteration_projection_ablation.pdf)

</details>

## Data, compact results, and checkpoints

- `data/`: six small frozen OU inputs, three eight-state test-bank crops, and frozen B6 parameters. The same bytes are packaged in `tangent_actor/_data/` so installed wheels work outside the repository.
- `results/`: the frozen protocol, compact historical CSV/JSON summaries, ablation and high-dimensional reports, and four historical PDF figures. Missing/incomplete cells remain identified; smoke results are not substituted for paper results.
- `artifacts/`: external retention manifests with sizes and SHA-256. No raw predictions, large reference NPZ, cache, logs, or checkpoint binary is tracked by this candidate.

Two representative paper checkpoints are supplied in a **separate handoff artifact**: HJB-Log d50, seed 0, iteration 4; joint-concave d100, seed 0, iteration 3. Both original bytes and a portable state-dict conversion are retained. After unpacking that artifact next to this directory:

```bash
python examples/evaluate_checkpoint.py \
  --checkpoint ../handoff/checkpoints/hjb_log_d50_mature_s0_a4.pt \
  --bank test_bank_hjb_log_d50_tiny.npz
python examples/evaluate_checkpoint.py \
  --checkpoint ../handoff/checkpoints/joint_concave_d100_k2_mature_s0_a3.pt
```

The eight-state, 16-path examples verify loading and finite evaluation. The historical accuracy numbers in the checkpoint manifest use 960 states, 1,024 paths and 64 time steps; these examples do not reproduce those statistics. All original checkpoints require retention. “Outside ordinary Git” never means “can be deleted.” No external hosting URL has been invented.

## Repository layout

```text
TangentActor/
|-- tangent_actor/          # reusable actors, FK/MCV kernels, PDE interfaces
|-- configs/                # smoke, mature-budget, and ablation configurations
|-- examples/               # training and checkpoint-evaluation examples
|-- tests/                  # 44 release-validation tests
|-- data/                   # small frozen inputs and tiny test-bank crops
|-- results/                # compact historical results and vector figures
|-- assets/figures/         # manuscript visuals and GitHub PNG previews
|-- artifacts/              # retention/checkpoint manifests, not binaries
|-- scripts/                # training, data audit, and figure utilities
`-- docs/                   # algorithm, provenance, scope, and validation notes
```

## Verification and provenance

See [TEST_REPORT.md](TEST_REPORT.md) for the Delta validation,
[WINDOWS_VALIDATION.md](docs/WINDOWS_VALIDATION.md) for the independent Windows
revalidation, [SOURCE_PROVENANCE.md](docs/SOURCE_PROVENANCE.md) for per-file
origins and commits, [RUNNER_SCOPE.md](docs/RUNNER_SCOPE.md) for packaging
changes and reproduction limits, and [RELEASE_NOTES.md](RELEASE_NOTES.md) for
remaining publication requirements. `SHA256SUMS` verifies the merged release
files; the original Delta candidate manifest is retained separately.

The private preservation directory is outside this candidate. It contains archival history, original absolute source locators and the full inventory and must not be published as part of the public source repository.
