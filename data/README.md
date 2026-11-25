# Bundled small inputs

`manifest.json` records the exact source path relative to its original repository, source revision, transformation, bytes and SHA-256 for every data file. Each file has a byte-identical package-resource mirror in `tangent_actor/_data/`.

- `ou_gmm_d{10,20,50,200,400}.npz`: the existing frozen five-component OU/GMM inputs, copied byte for byte. These are small parameters needed to run the benchmark, not new synthetic replacement inputs.
- `test_bank_hjb_log_d10_tiny.npz`, `test_bank_hjb_log_d50_tiny.npz`, `test_bank_joint_concave_d100_tiny.npz`: deterministic first-eight-row crops of the corresponding 960-state frozen banks. They contain time/state data for loading and evaluation tests, not enough samples to reproduce paper statistics.
- `b6_frozen_parameters.json`: beta/gamma selections extracted from the existing frozen high-dimensional parameter file; no parameter search was rerun.

For OU/GMM at d=100, run `python -m tangent_actor.prepare_ou` once. It downloads the two original parameter tensors from the pinned upstream revision, verifies both SHA-256 digests, and caches the input under `~/.cache/tangent-actor/`. Set `TANGENT_ACTOR_DATA_DIR` to choose a different cache directory. The other examples run offline.

Use `python scripts/verify_data.py` to check the nine bundled files. NumPy loads use `allow_pickle=False`. Smoke training states and Brownian paths are generated deterministically from the configuration seed. Dense-Fourier parameter generation uses the exact source seed namespace and draw order; no full reference array is needed to run it.

Large raw reference NPZ, predictions and caches are represented in `artifacts/external_artifacts_manifest.json`. They remain at their original locations; omission from ordinary Git gives no permission to delete them. The [third-party notices](../THIRD_PARTY_NOTICES.md) identify the upstream 100D input and its redistribution status.
