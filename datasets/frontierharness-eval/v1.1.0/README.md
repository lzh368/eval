# FrontierHarness Eval v1.1 task data

This directory is the dedicated data source for the FrontierHarness Eval v1.1 package in the PenguinHarness Evaluation Center. It pins 62 Harbor tasks: 45 from Terminal-Bench 2.1 and 17 from Terminal-Bench 4.

The reference release is [FrontierHarness Eval v1.1.0 on Harbor Hub](https://hub.harborframework.com/datasets/frontier-harness-eval/frontier-harness-eval), content digest `sha256:9236400fc1a6619eb72a663445c580417be9bbbab32f816c7dff76d0a96ab24a`. The [official publication manifest](https://github.com/frontier-harness-eval/eval/blob/84a29789534af5b316df642be279c23c84caa2e4/datasets/dataset.toml) identifies the original release. [dataset.json](dataset.json) records the paths, SHA-256 checksums, and executability of all 953 original files.

## Task sources

| Tasks | Pinned Git source |
| --- | --- |
| 45 TB2.1 | [Terminal-Bench 2.1](https://github.com/harbor-framework/terminal-bench-2-1/tree/12b7565679ce5006230b820666353673a133db93) |
| 10 TB4.0 | [Terminal-Bench 4.0](https://github.com/harbor-framework/terminal-bench/tree/452bf305c6daa62fc59061d22133a7cbc7c1572e) |
| 7 TB4.0 | [Community SEC-E task source](https://github.com/Prism-Shadow/terminal-bench/tree/03157e43c49a23ed5b261edab33b1ee1e6a1c9ab/penguinharness-benchmark-sec-e/tasks) |

The `sources/` submodules pin each upstream commit. Each directory in [tasks/](tasks/) links its task tree and contains any required v1.1 configuration overrides. There are 11 such files: 10 `task.toml` files and one Compose file for `intrastat-meldung`. Their bytes match the published Harbor release. All other files come from the pinned Git sources. Original licenses and notices remain with the upstream sources.

## Prepare a Harbor checkout

From the repository root at the Git commit linked in the Case, use Python 3.11+ and Git:

```bash
python3 datasets/frontierharness-eval/v1.1.0/materialize.py --output .frontier-data/frontier-harness-eval
```

The helper uses existing submodule checkouts when present. Otherwise it fetches the selected task paths from those same commits using sparse Git checkouts. It verifies each file before publishing the output directory. The original task names, including `install-windows-3.11`, are preserved for Harbor's `-i` selector. The data preparation step does not run a task.

Pass `-p .frontier-data/frontier-harness-eval` to the Harbor command from the Case. Check out the shared [PenguinHarness adapter](https://github.com/Prism-Shadow/penguin-harness-benchmark/tree/main/agents) separately and record its commit for the trial.
