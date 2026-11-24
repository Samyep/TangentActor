# Independent Windows validation

Date: 2026-11-24

The downloaded source and checkpoint handoff archives were independently
validated after transfer from Delta.

## Archive integrity

| Archive | Bytes | SHA-256 | Result |
|---|---:|---|---|
| `TangentActor_source_candidate_20261124.tar.gz` | 3,711,577 | `645dde9f445b3052a0b386d4efe7aa3bec73cba4d7f6bb5771959c780af57716` | PASS |
| `TangentActor_checkpoint_handoff_20261124.tar.gz` | 7,433,602 | `d25fff056dd5801e0be500059fd1ef8728646fe3c76a20650346b9f7b65ff590` | PASS |

The source archive contained 118 tar entries under one `TangentActor/` root;
the checkpoint archive contained seven entries under one `handoff/` root. No
absolute path, parent traversal, or symbolic link was present. All 117 entries
in the source candidate's internal checksum file matched. All four checkpoint
binaries matched their handoff checksums.

## Environment

- Windows 10 build 26200
- Python 3.11.9
- NumPy 1.26.4
- PyTorch 2.6.0+cu126
- SciPy 1.14.1
- CUDA visible, but release tests and checkpoint demonstrations executed on CPU

The package was installed editable with its test extra in a temporary virtual
environment using system-site scientific dependencies.

## Results

```text
44 passed in 51.65s
```

Both portable representative checkpoints also loaded and evaluated on their
eight-state demonstration banks:

| Checkpoint | Finite | MCV variance reduction | Nonfinite count |
|---|---:|---:|---:|
| HJB-Log, d=50, seed 0, iteration 4 | yes | 10.0243x | 0 |
| Joint-concave, d=100, seed 0, iteration 3 | yes | 4.4071x | 0 |

A second public-content scan found no private machine path, private username,
private-key marker, GitHub token pattern, symbolic link, or invalid JSON file.
After validation, all original checksummed candidate files still matched.

## Scope

This validates package integrity, installation, tests, portable checkpoint
loading, and finite small-bank evaluation. It does not rerun the full paper GPU
study or claim that the small checkpoint demonstrations reproduce paper RMSE.
