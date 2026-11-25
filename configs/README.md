# Configurations

`smoke_hjb_log.json` and `smoke_joint.json` use dimension 4, width 16, two layers, 24 training states, 12 validation states, eight paths, four label steps, 12 optimizer steps and two actor updates. They run on CPU with two threads. All outputs go to a new directory specified by the caller.

The nine `paper_*.json` files preserve the mature algorithm budgets from the recorded source configurations: 8,192 training states, 512 validation states, 128 label paths, 32 label steps, width 384, depth 4, 5,000 optimizer steps, learning rate 0.00015, minibatch 512, checkpoint interval 250, four updates. The default dimension is 100 and seed is 0. The original standard, joint, MLP-failure and high-dimensional protocol files specify these same budgets. Evaluation defaults are 960 states, 1,024 paths and 64 steps.

These are portable algorithm configurations, not the complete paper experiment protocol. The paper protocol, available dimensions and exact original source revisions are in `results/suite_FROZEN_PROTOCOL.json`. `docs/RUNNER_SCOPE.md` describes random-stream and selector differences. In particular the MLP common-selector adaptation and the high-dimensional final-iterate selection must not be presented as exact historical reproduction.

`variant_*.json` start from the coupled nonconvex PDE and retain the mature budget: `standard` (joint network without terminal anchor), `no_terminal_anchor` (source terminal offsets without the vanishing correction factor), `no_mcv`, `no_updates`, and `low_rank` (rank 2, learned gradient output basis, full ambient input). Do not interpret their default full budgets as smoke configurations; tests reduce the sizes explicitly.

OU inputs support dimensions 10,20,50,100,200,400. For d=100, first run `python -m tangent_actor.prepare_ou` to prepare the upstream parameters. B6 frozen selections support 20,50,100,200,400. The MLP-failure driver requires dimension at least two. Other definitions validate their own dimension requirements. No data path, private scheduler account, or machine-specific model path is required.
