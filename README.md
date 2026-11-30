# PenguinHarness Evaluation on FrontierHarness Eval v1.1 (`lzh368/penguin-eval`)

This repository contains the complete evaluation results, reproduction configuration, and scrubbed execution evidence for **PenguinHarness `0.2.18`** ([`@prismshadow/penguin-cli@0.2.18`](https://www.npmjs.com/package/@prismshadow/penguin-cli)) on **FrontierHarness Eval v1.1** (`baseten/DeepSeek-V4.1-1017`, `thinking=max`).

- **Upstream Proposal Issue**: [frontier-harness-eval/eval#31](https://github.com/frontier-harness-eval/eval/issues/31)
- **Upstream Candidate PR**: [frontier-harness-eval/eval#43](https://github.com/frontier-harness-eval/eval/pull/43)
- **Candidate Package Directory**: [`results/candidates/penguinharness-v1.1-ds1017/`](results/candidates/penguinharness-v1.1-ds1017/)
  - [`REPORT.md`](results/candidates/penguinharness-v1.1-ds1017/REPORT.md) — Full 62-task × 4-round evaluation report, per-round breakdown, and task-level matrix
  - [`RUNNING-PENGUINHARNESS.md`](results/candidates/penguinharness-v1.1-ds1017/RUNNING-PENGUINHARNESS.md) — End-to-end Harbor reproduction guide
  - [`TRACES.md`](results/candidates/penguinharness-v1.1-ds1017/TRACES.md) — Guide to the 248-trial scrubbed trace archive & SHA-256 verification
  - [`observed-results.json`](results/candidates/penguinharness-v1.1-ds1017/observed-results.json) & [`run-config.json`](results/candidates/penguinharness-v1.1-ds1017/run-config.json) — Machine-readable telemetry and pinned configuration
- **Public 248-Trial Evidence Release**: [`penguinharness-v1.1-ds1017-evidence`](https://github.com/lzh368/penguin-eval/releases/tag/penguinharness-v1.1-ds1017-evidence)

---

## 1. Evaluation Protocol: 62 Tasks × 4 Independent Rounds (4-Round Mean)

Following the official **FrontierHarness Eval v1.1** evaluation protocol:
1. **Task Suite**: All **62 tasks** (`45` tasks from `Terminal-Bench 2` + `17` `FrontierHarness v1.1` additions) are evaluated without task filtering or cherry-picking.
2. **4-Round Averaging (`248` Total Scored Trials)**: We execute **4 independent full rounds** (`Round 1`–`Round 4`, `62 × 4 = 248` trials, `0` missing trials, `exception_info = null` on all `248` trials). All primary leaderboard metrics—**Overall Pass Rate (`68.55%`)**, **Single-Round Cost (`$8.01 / round`)**, **Cost per Task (`$0.1292 / task`)**, and **Cost per Resolved Task (`$0.1885 / pass`)**—are reported as the **exact 4-round average** across all 248 trials.
3. **Complementary Multi-Round Metrics**: Alongside the 4-round mean (`170 / 248`), we also report **`Pass@4`** (tasks solved in at least 1 of 4 rounds: `50 / 62`, **80.65%**) and **`4/4 Consistency`** (tasks solved in all 4 rounds: `33 / 62`, **53.23%**).

| Round / Aggregate | Overall (62 tasks) | Terminal-Bench 2 (45 tasks) | v1.1 Additions (17 tasks) | Uncached Input | Cached Input | Cache Hit Rate | Output Tokens | Provider Cost | Baseten Ref Cost |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Round 1** | `43 / 62` (**69.35%**) | `38 / 45` (**84.44%**) | `5 / 17` (**29.41%**) | `2,865,905` | `295,248,767` | `99.04%` | `4,512,741` | `$7.6634` | `$8.3418` |
| **Round 2** | `43 / 62` (**69.35%**) | `38 / 45` (**84.44%**) | `5 / 17` (**29.41%**) | `2,932,191` | `344,657,023` | `99.16%` | `4,986,299` | `$8.5059` | `$9.2758` |
| **Round 3** | `42 / 62` (**67.74%**) | `37 / 45` (**82.22%**) | `5 / 17` (**29.41%**) | `2,722,234` | `319,894,143` | `99.16%` | `4,849,529` | `$8.1481` | `$8.8754` |
| **Round 4** | `42 / 62` (**67.74%**) | `36 / 45` (**80.00%**) | `6 / 17` (**35.29%**) | `2,524,048` | `292,061,183` | `99.14%` | `4,667,412` | `$7.7243` | `$8.4025` |
| **4-Round Mean (per round)** | **`42.5 / 62` (68.55%)** | **`37.25 / 45` (82.78%)** | **`5.25 / 17` (30.88%)** | **`2,761,095`** | **`312,965,279`** | **`99.13%`** | **`4,753,995`** | **`$8.0104`** | **`$8.7239`** |
| **4-Round Total (248 trials)** | **`170 / 248` (68.55%)** | **`149 / 180` (82.78%)** | **`21 / 68` (30.88%)** | **`11,044,378`** | **`1,251,861,116`** | **`99.13%`** | **`19,015,981`** | **`$32.0416`** | **`$34.8955`** |
| **Pass@4 (at least 1/4)** | **`50 / 62` (80.65%)** | **`41 / 45` (91.11%)** | **`9 / 17` (52.94%)** | — | — | — | — | — | — |
| **4/4 Consistent Passes** | **`33 / 62` (53.23%)** | **`31 / 45` (68.89%)** | **`2 / 17` (11.76%)** | — | — | — | — | — | — |

---

## 2. Pareto Frontier Comparison (v1.1 Leaderboard + Penguin, 4-Round Average)

### 2.1 Pass Rate vs. Cost per Resolved Task (`$/pass`)
![Pareto Frontier: Pass Rate vs Cost per Pass](https://github.com/lzh368/penguin-eval/releases/download/penguinharness-v1.1-ds1017-evidence/pareto_cost_per_pass.png)

### 2.2 Pass Rate vs. Single-Round Total Cost (`$/round`)
![Pareto Frontier: Pass Rate vs Single-Round Total Cost](https://github.com/lzh368/penguin-eval/releases/download/penguinharness-v1.1-ds1017-evidence/pareto_total_cost.png)

---

> Below is the upstream FrontierHarness Eval v1.1 benchmark documentation for reference.

<h1 align="center">FrontierHarness Eval</h1>

<p align="center">
  <a href="https://frontierharness.org/leaderboard/v1.1/"><img alt="Live leaderboard" src="https://img.shields.io/badge/live-leaderboard-ff6418?style=flat-square" /></a>
  <img alt="Benchmark version" src="https://img.shields.io/badge/benchmark-v1.1-222222?style=flat-square" />
  <img alt="5 models on Baseten" src="https://img.shields.io/badge/models-5_on_Baseten-5019c5?style=flat-square" />
  <img alt="22 harness configurations" src="https://img.shields.io/badge/configurations-22-3979b8?style=flat-square" />
  <img alt="62 tasks" src="https://img.shields.io/badge/tasks-62-168a7d?style=flat-square" />
  <img alt="27,280 trials" src="https://img.shields.io/badge/evaluations-27%2C280-222?style=flat-square" />
</p>

<p align="center">
  <a href="https://frontierharness.org/leaderboard/v1.1/"><strong>Explore the live results →</strong></a>
  &nbsp;·&nbsp;
  <a href="#evaluate-your-own-harness"><strong>Evaluate your own harness →</strong></a>
</p>

<div align="center">
  <a href="https://frontierharness.org/leaderboard/v1.1/">
    <img src="assets/frontier-harness-v1.1-chart.png" width="100%" alt="FrontierHarness Eval v1.1: pass rate versus average cost per task for 22 harness configurations across all five models" />
  </a>
</div>

### Full results

All five models, 1,240 scored attempts per configuration, cheapest first. The [interactive report](https://frontierharness.org/leaderboard/v1.1/) shows each model and task.

| Harness | Cost per pass | Pass rate | Cache hit rate | Time per pass | Version |
| --- | --- | --- | --- | --- | --- |
| **Codex CLI** | **$0.937** | 61.1% | 93.9% | 43m 48s | `0.164.0` |
| Pi | $0.976 | 57.7% | 94.5% | 54m 01s | `1.4.0` |
| OpenCode v2 | $0.978 | 57.3% | 94.3% | **43m 43s** | `2.2.7` |
| Oh My Pi | $0.983 | 57.3% | 93.1% | 59m 13s | `18.12.6` |
| ZCode | $1.06 | **61.9%** | 92.0% | 57m 08s | `0.17.0` |
| KimiCode | $1.09 | 60.2% | 93.3% | 56m 04s | `2.3.1` |
| OpenCode v1 | $1.12 | 57.4% | 94.6% | 1h 02m | `1.19.4` |
| Maka | $1.13 | 57.7% | 91.5% | 57m 30s | `0.2.2-dev.92.20261019` |
| MiniMax Code | $1.14 | 56.8% | 92.3% | 1h 00m | `0.6.13` |
| DSH Minimal | $1.15 | 57.4% | 95.1% | 1h 03m | `0.2.1-rc.3` |
| Hermes Agent | $1.16 | 59.9% | 93.0% | 58m 26s | `0.22.5` |
| Cline CLI | $1.19 | 57.7% | 86.4% | 1h 01m | `3.0.73` |
| Grok Build | $1.20 | 60.0% | 92.4% | 1h 00m | `1.0.67` |
| Alma | $1.22 | 59.7% | 91.0% | 57m 08s | `0.4.212` |
| DSH Creator | $1.27 | 56.1% | 95.5% | 1h 07m | `0.2.1-rc.3` |
| DSH Standard | $1.27 | 55.0% | 94.6% | 1h 05m | `0.2.1-rc.3` |
| mini-SWE-agent | $1.29 | 58.6% | 94.7% | 59m 32s | `2.4.6` |
| DSH Code | $1.32 | 55.2% | 94.5% | 1h 06m | `0.2.1-rc.3` |
| Exo | $1.36 | 50.6% | 91.1% | 1h 07m | `825318306c0e` |
| GitHub Copilot CLI | $1.38 | 56.9% | 88.6% | 1h 04m | `1.0.103` |
| Claude Code | $1.55 | 58.9% | 94.3% | 1h 10m | `2.1.308` |
| Antigravity CLI | $1.63 | 55.0% | **95.6%** | 1h 06m | `1.4.6` |

## What is in this repository

```text
datasets/  # Harbor manifest and publication record
suites/    # Baseten suite (Harbor job config)
adapters/  # Runta environment with the model proxy, and a command agent
scripts/   # Suite launcher
```

## Evaluate your own harness

This procedure, from [frontierharness.org](https://frontierharness.org/leaderboard/v1.1/), runs the `oracle` agent on one task to test your setup.

1. Install uv, Harbor and the Runta CLI:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install "harbor[runta]"
npm install -g @runta/runta-cli   # macOS: brew install runta-dev/tap/runta
```

2. Sign in to Runta:

```bash
runta login
export RUNTA_CONFIG=~/.config/runta/config.toml
```

3. Run one task:

```bash
harbor run -d frontier-harness-eval/frontier-harness-eval@v1.1.0 -a oracle -e runta -l 1 --override-storage-mb 32768
```

4. Show the results:

```bash
harbor view jobs
```

To test your harness, replace `-a oracle` with your Harbor agent. To run all 62 tasks, remove `-l 1`.

## How to run it

### Let an agent drive it

Give this prompt to a coding agent:

```text
Install uv, then Harbor (`uv tool install "harbor[runta]"`) and the Runta CLI (`brew install runta-dev/tap/runta` on macOS, `npm install -g @runta/runta-cli` on Linux). If `runta ps` fails, ask me to run `runta login`. Then run:

export RUNTA_CONFIG=~/.config/runta/config.toml
harbor run -d frontier-harness-eval/frontier-harness-eval@v1.1.0 -a oracle -e runta -l 1 --override-storage-mb 32768

Report whether the task passed and the job folder under ./jobs/.
```

<details>
<summary><strong>Run the Baseten suite</strong></summary>

The suite has all 22 configurations, in the order of the results table, at the published versions.

- Harbor built-in agents run 10 of them: Codex CLI, Pi, KimiCode, OpenCode v1, MiniMax Code, Grok Build, mini-SWE-agent, GitHub Copilot CLI, Claude Code and Antigravity CLI. Harbor installs the latest Antigravity CLI; it cannot pin `1.4.6`.
- `adapters/command_agent.py` runs the other 12 from install and run scripts in the suite: OpenCode v2, Oh My Pi, ZCode, Maka, Hermes Agent, Cline CLI, Alma, Exo and the four DSH profiles.
- Each runtime starts a LiteLLM proxy on `127.0.0.1:4011`. It accepts OpenAI, Anthropic and Gemini requests, sends them to Baseten, and sets effort `max` and 131,072 output tokens. Requests for fewer than 1,024 tokens keep their limit.
- Alma and Exo need source archives that are not in this repository: `jobs/alma-source-0.4.212.tar.gz` and `jobs/exo-825318306c0e.tar.gz`. Without them, the launcher leaves the two configurations out and shows a warning.

In `suites/baseten-eval.json`, `agent_defaults` applies to all agents, a list item `"@name"` inserts the snippet `name`, and `{alias}` and `{model_id}` change to the model for each job.

1. Install from the repository root:

```bash
uv sync --locked
```

2. Set two environment variables. Runta puts your Baseten key into each model request, so the key never goes into the runtime.

```bash
export RUNTA_MODEL_PROVIDER=<runta-baseten-provider-id>
export PROVIDER_STUB_KEY=<any-non-secret-placeholder>
```

3. Do a dry run (5,456 trials per model, or 4,960 without Alma and Exo):

```bash
uv run python scripts/run_baseten_eval.py --dry-run
uv run python scripts/run_baseten_eval.py --model kimi-k3 --tasks '*/fix-git' --attempts 1 --dry-run   # smoke test
```

4. Start the run:

```bash
uv run python scripts/run_baseten_eval.py
```

</details>

## Keeping a result comparable

- Use the pinned `frontier-harness-eval/frontier-harness-eval@v1.1.0` dataset.
- Use one of the five models on Baseten at effort `max`, with 131,072 output tokens per request at most.
- Use a new Runta runtime per trial, with the task's vCPU, memory and timeout, and a 32 GB disk.
- Score 4 attempts per task. Run infrastructure errors again; do not score them.

## Methodology

- **Tasks:** 62 command-line tasks in one Harbor dataset.
- **Models:** GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open and Kimi-K3 on Baseten.
- **Trials:** 62 tasks × 22 configurations × 4 attempts × 5 models = 27,280.
- **Runtime:** 1–4 vCPU, 2–8 GB memory, 32 GB disk, 15-minute to 8-hour agent timeout.
- **Scoring:** pass rate is verifier passes divided by scored attempts. Timeouts get a grade. Reward hacking is a fail.
- **Cost:** list price × reported tokens.

## Use the data

```bash
grep -A1 '^name = ' datasets/dataset.toml   # task packages and digests
```

To get a task definition, use `harbor download <package>@<digest>`.

## Sponsor

Runta supplied the isolated runtimes for all 27,280 trials.

<p align="center">
  <a href="https://runta.com"><img src="assets/runta-sponsor.svg" width="300" alt="Sponsored by Runta" /></a>
</p>
