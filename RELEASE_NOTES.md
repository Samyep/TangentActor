# Release notes — candidate 20261124

The original standalone code and the bundled 4D CPU example checkpoint use the [MIT License](LICENSE). Original figures use [CC BY 4.0](docs/LICENSE_STATUS.md). [CITATION.cff](CITATION.cff) identifies the manuscript.

Included: actual full-ambient terminal-aware actors; standard joint and terminal-aware joint actors; state-dependent tangent linearization; linear FK and pathwise gradient labels; predictable MCV and differentiated corrected payoffs; original fitting kernels and iterative updates; paired plain/MCV evaluation; learned low-rank output basis; terminal-anchor/MCV/update ablations; generic benchmark/driver interfaces; the seven main PDE definitions plus B6 and Dense-Fourier; nine mature-budget configurations and two CPU smoke configurations.

Small bundled data comprise five byte-identical frozen OU inputs, three eight-state test-bank crops, and frozen B6 parameters, with packaged-resource mirrors. Compact historical protocol, results, negative ablations, high-dimensional snapshot and four PDF figures are preserved. A trained 4D checkpoint from the CPU example is included under `examples/weights/`. The full paper checkpoints are archived separately.

The retention inventory covers 22,572 original experiment artifacts (65,958,434,077 bytes), including 17,932 checkpoint/pickle candidates, plus a separate supplemental upstream/dependency tensor inventory. Two representative checkpoints are copied into an independent handoff artifact, retaining original and portable forms. Nothing in this package permits deletion of an original artifact.

Executed validation: 44/44 CPU tests passed; both complete smoke examples, both representative checkpoint evaluations, ten data checksums and an isolated wheel installation/run passed. Original numerical definitions in fifteen whole modules pass AST comparison; recorded source snapshot hashes match their named commits. See TEST_REPORT.md for actual numbers and preparation failures.

Release scope:

1. The 100D OU/GMM input is prepared on demand from its original upstream source. See [third-party notices](THIRD_PARTY_NOTICES.md).
2. The release includes one small example weight. The historical paper checkpoints are documented in the inventory.
3. Bulk checkpoint metadata is retained conservatively: unknown config/seed/iteration/metric fields are marked unknown. Only representatives have been fully inspected. A containing source revision does not prove an embedded training revision.
4. This is an algorithm release, not a complete cluster-study reproduction. Portable random streams and selector differences are documented; high-dimensional formal expansion results remain incomplete in the historical snapshot. CPU smoke results are not paper accuracy evidence.
5. Private preservation material must remain separate: it includes original absolute paths, commit metadata, inventory, full history and binary patches. The archived detached twelve commits have not been equated with any ICE commit chain.

The three existing source worktrees were left unchanged; exact before/after records are in the private preservation handoff. The sole authorized addition to their common Git repository is refs/archive/tangentactor/icml-fidelity-20261018. All new release files live in the designated new directory.
