# Third-party materials

The project MIT license applies to Tangent-Actor's original software. Each third-party component retains its own terms. The runtime dependencies NumPy, SciPy and PyTorch are installed separately.

## OU/GMM 100-dimensional benchmark input

To run the 100-dimensional benchmark, use `python -m tangent_actor.prepare_ou`. It downloads the following numerical inputs directly from the Deep Picard Iteration repository and checks their SHA-256 digests before converting them to NumPy arrays in a local cache:

- [Mean tensor](https://github.com/DeepOptimalControl/DeepPicardIteration/blob/e8616c2f531c9f95299b246a13c1180b8f02822a/scripts/hjb/mean_100d_ms%3D1.0_vs%3D2.0_5.pt)
- [Mixture weights](https://github.com/DeepOptimalControl/DeepPicardIteration/blob/e8616c2f531c9f95299b246a13c1180b8f02822a/scripts/hjb/pi_100d_ms%3D1.0_vs%3D2.0_5.pt)

The [upstream revision](https://github.com/DeepOptimalControl/DeepPicardIteration/tree/e8616c2f531c9f95299b246a13c1180b8f02822a) contains no license file or redistribution grant in its README. Tangent-Actor grants no additional rights in those tensors. The current source tree and wheel omit these two tensors. The initial private release candidate included a NumPy conversion of their numerical values. The other five OU/GMM dimension files were generated with project seeds; their means and weights were sampled rather than copied from these two tensors.

The [data manifest](https://github.com/Samyep/TangentActor/blob/main/data/manifest.json) identifies the inputs and the hashes of their packaged copies. Third-party artifacts named only in the retention manifests remain subject to their own terms.
