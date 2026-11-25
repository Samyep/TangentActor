# Example and historical checkpoints

The [bundled example weight](../../examples/weights/joint_d4_smoke.pt) comes from [the CPU training configuration](../../configs/smoke_joint.json), seed 0, selected update 1. It is distributed under [MIT](../../LICENSE). Its SHA-256 is `9ba64bb679928e9887ec51f3348977477f6a1dcfc90fcab31298237218b384cd`. Follow the [evaluation example](../../README.md#try-an-example-checkpoint) to load it.

## Historical paper checkpoints

The two trained Tangent-Actor models below are recorded for provenance. The private handoff contains original and portable parameters. They are outside the scope of the example download.

| Model | Portable filename | Verification |
| --- | --- | --- |
| HJB-Log, d=50, seed 0, iteration 4 | `hjb_log_d50_mature_s0_a4.pt` | [Original and portable SHA-256](representatives.json) |
| Joint-concave, d=100, seed 0, iteration 3 | `joint_concave_d100_k2_mature_s0_a3.pt` | [Original and portable SHA-256](representatives.json) |

The handoff archive is named `TangentActor_checkpoint_handoff_20261124.tar.gz` (7,433,602 bytes). Its SHA-256 is `d25fff056dd5801e0be500059fd1ef8728646fe3c76a20650346b9f7b65ff590`. The archive was verified privately. The software release includes only the small CPU example linked above. The [CPU training examples](../../README.md#run-on-cpu) generate fresh checkpoints and can be run immediately.

## Retention inventory

Every original checkpoint requires retention. Absence from ordinary Git is not a deletion recommendation.

`manifest.json` enumerates the 17,932 inventoried experiment checkpoint/pickle candidates with an artifact ID, PDE, dimension, seed, iteration, source revision/locator, bytes, SHA-256, configuration and expected-metric fields. Unknown or filename-only metadata is explicitly left null or unverified. Files are not bulk-deserialized merely to guess their provenance. Some entries are cache or third-party model candidates, not verified trained TangentActor models.

`support_assets.json` separately enumerates upstream parameter tensors and dependency model assets found in baseline/portable source directories. They are retained but are not counted as fitted TangentActor checkpoints. `../external_artifacts_manifest.json` inventories every original result/data artifact, including large reference arrays.

`representatives.json` provides fully inspected metadata for two demonstration checkpoints: HJB-Log d50, seed 0, actor iteration 4; joint-concave d100, seed 0, iteration 3. Their original files and portable conversions are in the separate handoff/checkpoints artifact, outside ordinary Git. The manifests provide both original and portable SHA-256. Strict state-dict restoration and finite CPU evaluation were tested. The expected historical metrics use the full paper evaluation budget; the tiny example is not a statistical reproduction.

Origin prefixes such as `delta_primary:` are logical identifiers. Actual source paths are recorded in the private preservation inventory, not hardcoded in public runtime code.
