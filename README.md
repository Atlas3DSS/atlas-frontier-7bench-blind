<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

# Atlas Frontier 7-Bench Blind (`Pre-Retraining Full-Arch Evaluation`)

```text
STATUS: PRE_REGISTERED_BEFORE_EXECUTION
RUNS_EXECUTED: 0
BLIND_BITS_OPENED: 0
RETRAINING_APPLIED: false
CERTIFIES_ZERO_UNKNOWNS: false
```

This repository is externally timestamped on GitHub **before a single benchmark task is executed** (`2026-12-19`, pre-`14:00 PST` freeze). It pre-registers a strict **`0`-bit blind, side-by-side** evaluation of Atlas 3D's unified **pre-retraining** full architecture (`atlas-ingine` + host-enforced Verified Ledger commit-or-keep gating + Hybrid `INGSTAT1` quantized KV/GDN state beaming + Structured PVS cold-archive indexing + blind outer verification) against open-weight baselines across all seven benchmarks from the December 2026 frontier comparison chart.

## Hard Anti-Cheating & Scope Rules

1. **Zero retraining in this release:** Every Atlas arm uses frozen, unmodified upstream open model weights wrapped strictly in our inference, memory, routing, and deterministic verification architecture. Post-retraining evaluations will open in a separate tagged phase after this blind suite closes.
2. **Matched-harness side-by-side live arms (zero cherry-picking, unconditional denominators):** Every completed suite reports all tasks (`resolved / total_tasks`, including timeouts, errors, and empty retries) across three identical-harness arms on the same host and sandbox:
   - **Arm A (Live External Open-Weight Baseline):** Stock `meta-models/Muse-Glimmer-1.5-30B` (open-weight 30B model on Hugging Face, zero Atlas overlay).
   - **Arm B (Raw Base Trunk Control):** Unmodified base open-weight trunk(s) (`Qwen3.5/3.8` / `Ergo-1T` snapshot frozen at `14:00 PST`, zero Atlas overlay).
   - **Arm C (Atlas Unified Pre-Retrain Full-Arch):** Exact same unmodified base weights as Arm B inside our full host-verified architecture (`author != auditor`).
3. **Zero Claude execution (Hard Axiom 0):** Published `Claude Fable 5 (max for AA)` numbers are recorded below strictly as static external published references from the public comparison table. Zero Anthropic/Claude APIs, harnesses, or models are executed in this benchmark.
4. **Honest public-split provenance labeling:** Where Artificial Analysis hosts a private full leaderboard split (`AA-Briefcase v1.1` Elo, `GDP.pdf-AA`), we execute the official open public benchmark (`AA-Briefcase-Lite` via `Stirrup`; `sleepyheeler/GDP.pdf` held-out CC-BY-4.0 `test` split — never trained on) and explicitly label split provenance instead of conflating subset scores with private AA leaderboards.
5. **Append-only blind unseal:** Raw per-task transcripts, verifier exit codes, metered GPU power/cost, and `SHA256SUMS.txt` are sealed read-only (`0444`) before unsealing and pushed append-only directly to this repository whether Arm C wins, ties, or loses.

## Pre-Registered 7-Benchmark Matrix

*External published reference columns are copied verbatim from the public Meta / Artificial Analysis / Terminal-Bench / Qwen comparison chart (note: upstream agent setups differed; Fable used Claude Code on Science and best-of-two on DeepSWE; AA tested Fable at max with Opus 4.8 fallback; GDP.pdf and AutomationBench used earlier rounded AA figures). All live Arm A / B / C cells are `PENDING_BLIND_RUN` until sealed execution completes.*

| Category | Benchmark | Upstream Harness & Dataset Pin | Public Split Scope | Published Ref: Muse Glimmer 1.5 (xhigh) | Published Ref: Claude Fable 5 (max for AA)* | Live Arm A: Stock `Muse-Glimmer-1.5-30B` | Live Arm B: Raw Base Trunk | Live Arm C: Atlas Pre-Retrain Full-Arch |
|---|---|---|---|---:|---:|---:|---:|---:|
| **Agents** | **AA-Briefcase v1.1** | `ArtificialAnalysis/AA-Briefcase-Lite` + `ArtificialAnalysis/Stirrup` | Official Apache-2.0 public subset (`-Lite`; full v1.1 Elo is AA-private) | `1,547` (Elo) | `1,532` (Elo) | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **GDP.pdf-AA** | `sleepyheeler/GDP.pdf` (`test` split, CC-BY-4.0, `not-for-training`) | Public held-out `test` split (AA private judge/split differences labeled) | `26.8` | `24` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **AutomationBench-AA** | `zapier/AutomationBench` (`arXiv:2604.18934`) | Full official open repo | `65.0` | `54` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **Terminal-Bench-Science 0.1** | `harbor-framework/terminal-bench-science@v0.1.0` (Harbor + Docker) | Full official open suite (`v0.1.0`) | `18.1` | `21.4` | `PENDING` | `PENDING` | `PENDING` |
| **Coding** | **DeepSWE v1.1** | `datacurve-ai/deep-swe` + `datacurve/deep-swe` (`113` tasks, Harbor + Docker) | Full official open suite (`113` tasks) | `74.1` | `70.0` | `PENDING` | `PENDING` | `PENDING` |
| **Coding** | **Terminal-Bench 4.1-AA** | `harbor-framework/terminal-bench@v4.1.0` (Harbor + Docker) | Full official open suite (`v4.1.0`) | `34.9` | `41.9` | `PENDING` | `PENDING` | `PENDING` |
| **Reasoning** | **MLCR-AA** | `Wisedocs-AI/medical-long-context-reasoning` + `Wisedocs/mlcr-dataset` | Full official open suite (`gated=False`) | `23.3` | `20.6` | `PENDING` | `PENDING` | `PENDING` |

## Statistical & Falsification Rules

- **Primary metric per suite:** Unconditional exact pass rate (`passed / total_tasks`) plus exact two-sided McNemar test (`Arm C vs. Arm B` and `Arm C vs. Arm A`), Wilson 95% confidence intervals, wall-clock latency, metered energy (`Wh`), and `$ / verified solve`.
- **Kill condition (`F-ARCH-0`):** Any suite where Arm C fails to beat Arm B (`exact McNemar p >= 0.05` or negative delta) or incurs silent regressions under Verified Ledger gating is logged verbatim as a failure/null without post-hoc task filtering or retry inflation.
- **No cherry-picking:** No task may be dropped after execution begins; infrastructure failures (Docker timeout, OOM, API drop) remain in the denominator and are reported separately alongside clean completions.

## Verify Pre-Registration Offline

```sh
python3 verify_prereg.py && sha256sum -c SHA256SUMS.txt
```
