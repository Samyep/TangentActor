# Checkpoint retention inventory

Every original checkpoint requires retention. Absence from ordinary Git is not a deletion recommendation.

`manifest.json` enumerates the 17,932 inventoried experiment checkpoint/pickle candidates with an artifact ID, PDE, dimension, seed, iteration, source revision/locator, bytes, SHA-256, configuration and expected-metric fields. Unknown or filename-only metadata is explicitly left null or unverified. Files are not bulk-deserialized merely to guess their provenance. Some entries are cache or third-party model candidates, not verified trained TangentActor models.

`support_assets.json` separately enumerates upstream parameter tensors and dependency model assets found in baseline/portable source directories. They are retained but are not counted as fitted TangentActor checkpoints. `../external_artifacts_manifest.json` inventories every original result/data artifact, including large reference arrays.

`representatives.json` provides fully inspected metadata for two demonstration checkpoints: HJB-Log d50, seed 0, actor iteration 4; joint-concave d100, seed 0, iteration 3. Their original files and portable conversions are in the separate handoff/checkpoints artifact, outside ordinary Git. The manifests provide both original and portable SHA-256. Strict state-dict restoration and finite CPU evaluation were tested. The expected historical metrics use the full paper evaluation budget; the tiny example is not a statistical reproduction.

Origin prefixes such as `delta_primary:` are logical identifiers. Actual source paths are recorded in the private preservation inventory, not hardcoded in public runtime code. No artifact has been uploaded and no download URL is claimed. The owner must select external hosting before general distribution. Do not point public scripts at a stale private checkpoint path.
