<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

# Omnitron Pre-Alpha: 18-Benchmark x 5-Model Blind Paired Matrix (`Small · Middle · Big / Ergo-1T`, Pre-Retraining)

```text
STATUS: PRE_REGISTERED_BEFORE_EXECUTION (v4: FULL SPECTRUM SMALL/MIDDLE/BIG, 18 BENCHES x 5 MODELS INCL. AMAZON ERGO-1T + PARETO + 24/32/96GB/1M+ + RUNTIME H2H)
HARNESS_LABEL: Omnitron Pre-Alpha (Frozen 14:00 PST Architecture, ZERO Retraining)
RUNS_EXECUTED: 0
BLIND_BITS_OPENED: 0
RETRAINING_APPLIED: false
CERTIFIES_ZERO_UNKNOWNS: false
```

## Plain Overview

- **What breaks without it:** Picking one flattering model or tuning a harness after seeing evaluation tasks conceals where an architecture fails on perception, closed-book knowledge, or multilingual parity.
- **What it does:** Externally timestamps a **`2 x 5` paired, `0`-bit blind factorial evaluation** (`Stock` raw baseline vs. frozen `Omnitron Pre-Alpha`, zero weight retraining) across **all 18 benchmarks** and **all 5 unmodified open-weight checkpoints** (`Inkling-2-Mini`, `Muse-Glimmer-1.5-30B`, `Qwen3.8-27B`, `Qwen4-35B-A3B`, and `Amazon Ergo (1T)`) on GitHub before a single task runs (`2026-12-19`, pre-`14:00 PST` freeze).
- **How to use it:** Run `python3 verify_prereg.py && sha256sum -c SHA256SUMS.txt` offline (`0` external dependencies) to check manifest hashes and zero-leak hygiene, or inspect [`PREREGISTRATION.json`](./PREREGISTRATION.json) directly before append-only shards unseal.

### Opt-In Integration Hooks

All files here are plain JSON, Markdown, Python 3 stdlib, and SHA-256 text with zero vendor lock-in:

- **Standalone offline verification:** Run `python3 verify_prereg.py && sha256sum -c SHA256SUMS.txt` to validate all `4` tracked files, Axiom-0 license blocks, and hygiene checks with stock Python 3.
- **Optional local inference (`atlas-ingine`):** Users reproducing the Beat-3 local runtime head-to-head (`tok/s`, `tok/s/W`, peak VRAM) or serving local quantized weights can inspect [`Atlas3DSS/atlas-ingine`](https://github.com/Atlas3DSS/atlas-ingine) (Apache-2.0 C++/CUDA server); optional and independent of this repository.
- **Optional verification and omni-modal tools (`omni`):** Users evaluating host-enforced commit-or-keep gating or modular authorization/decision primitives can inspect [`Atlas3DSS/atlas-verified-ledger`](https://github.com/Atlas3DSS/atlas-verified-ledger), [`Atlas3DSS/atlas-decision-966`](https://github.com/Atlas3DSS/atlas-decision-966), and [`Atlas3DSS/atlas-omni-wallet`](https://github.com/Atlas3DSS/atlas-omni-wallet); standalone and opt-in with zero forced workflow.

---

## Technical Pre-Registration Specification

### Factorial Design (`2 x 5`, `18` Benchmarks, Zero Retraining)

- **Factor 1 (Harness):** **`Stock (Raw Baseline)`** vs. **`Omnitron Pre-Alpha`** (frozen `14:00 PST` host-verified architecture: [`atlas-ingine`](https://github.com/Atlas3DSS/atlas-ingine), Verified Ledger commit-or-keep gating, Hybrid `INGSTAT1` quantized KV/GDN state beaming, Structured PVS cold-archive routing, abstain-by-default verification, and blind outer checking, with **zero weight retraining**).
- **Factor 2 (Five Open-Weight Base Models Spanning Small, Middle, and Big `1T+`, Matched Same Weights):**
  1. **Small:** `Inkling-2-Mini`
  2. **Middle (30B Dense VLM):** `meta-models/Muse-Glimmer-1.5-30B`
  3. **Middle (27B Hybrid):** `Qwen3.8-27B`
  4. **Middle (35B MoE):** `Qwen/Qwen4-35B-A3B`
  5. **Big (`1T` Frontier Class, omitted from Meta's Beat-1 table and marked unsupported on every single GPU in Beat-2):** `Amazon Ergo (1T)` *(paired directly with our Vast burst blind run; tests whether Omnitron Pre-Alpha scales architectural lift up to `1T` and reduces output tokens below Meta's Beat-2 `~170M` point)*
- **Why this exposes failures if we are wrong:** Running the **same five unmodified open-weight checkpoints** both raw and inside `Omnitron Pre-Alpha` isolates the exact architectural lift (`Δ = Omnitron - Stock`) on every benchmark, exposing both where the harness produces cross-model gains and where raw perception, closed-book knowledge, or multilingual gaps refuse to budge.
- **Zero Claude execution (Hard Axiom 0):** Published `Claude Fable 5 (max for AA)` figures appear strictly as static external references where published in the source table. Zero Anthropic/Claude models, APIs, or harnesses are executed.

### Pre-Registered Priors & Ego-Pop Watch Zones (Locked Before Running)

- **`STRONG_UP` (Betting Omnitron wins cleanly across models):**
  - `AA-Omniscience v1.1`: Abstain-by-default Verified Ledger gating should eliminate negative confident-bluff penalties (`-5.9` to `-32.0` stock).
  - `MLCR-AA`: Hybrid `INGSTAT1` + Structured PVS routing should cut long-context filler dilution (especially where `Qwen4-35B-A3B` stock collapsed to `5.6`).
  - `Siren AgentDojo (attack ↓ / benign ↑)`: Host-enforced Verified Ledger gating and untrusted-proposal separation should suppress prompt-injection attacks while holding benign task completion.
- **`UP` (Betting Omnitron lifts multi-step reliability via commit-or-keep gating & outer test verification):**
  - `DeepSWE v1.1`, `Terminal-Bench 4.1-AA`, `Terminal-Bench-Science 0.1-AA`, `AutomationBench-AA`, `AA-Briefcase v1.1` (`AA-Briefcase-Lite`), `GDP.pdf-AA`, `Agents' Last Exam (ALE v1.1)`.
- **`EGO_POP_WATCH` (Explicitly flagged where harness-only scaffolding may stall, tie, or hurt):**
  - **Vision / GUI / Video Perception (`OSWorld v2.1`, `ScreenSpot Pro`, `Chartography`, `VideoMME v2`):** Scaffolding cannot fix blind pixel perception (`+Python` tool loops test agentic crop/zoom only; text-only checkpoints marked `N/A_TEXT_ONLY`).
  - **Closed-Book Hard Knowledge / Competitive Coding (`HLE Diamond-AA`, `FrontierCode-AA 2.0`):** Verification cannot invent absent domain proofs or competition algorithms.
  - **Multilingual Parity (`Omnilingual GAIA non-en`, `Multiloko gap EM ↓`):** Our own thesis proved English-skewed calibration hurts non-English `4-6x`; any widening of `gap EM ↓` is logged verbatim as a failure.

### Full 18-Benchmark x 5-Model Matrix (`Small · Middle · Big / Ergo-1T`, Pre-Registered)

*Published reference columns record the upstream Meta / Artificial Analysis / Terminal-Bench / Qwen comparison tables verbatim (`Muse 1.5`, `Inkling 2 Mini`, `Qwen 3.8-27B`, `Qwen4-35B-A3B`, plus static `Fable 5` ref where published). Live paired `Stock -> Omnitron Pre-Alpha (Δ)` columns remain `PENDING` until sealed `0`-bit blind runs unseal append-only.*

| Category | Benchmark | Upstream Dataset & Harness Pin | Pre-Reg Bet | Pub Ref: `Muse 1.5` | Pub Ref: `Inkling 2 Mini` | Pub Ref: `Qwen 3.8-27B` | Pub Ref: `Qwen4-35B-A3B` | Pub Ref: `Fable 5`* | Live `Muse 1.5` (`Stock -> Omni`) | Live `Inkling 2 Mini` (`Stock -> Omni`) | Live `Qwen 3.8-27B` (`Stock -> Omni`) | Live `Qwen4-35B-A3B` (`Stock -> Omni`) | Live `Amazon Ergo 1T` (`Stock -> Omni`) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Agents** | **AA-Briefcase v1.1** | `ArtificialAnalysis/AA-Briefcase-Lite + ArtificialAnalysis/Stirrup` | `UP` | `1,547` | `1,263` | `1,391` | `1,485` | `1,532` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **GDP.pdf-AA** | `sleepyheeler/GDP.pdf (CC-BY-4.0 held-out test split, not-for-training)` | `UP` | `26.8` | `16.8` | `16.4` | `15.6` | `24` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **AutomationBench-AA** | `zapier/AutomationBench (arXiv:2604.18934)` | `UP` | `65.0` | `41.8` | `48.2` | `57.9` | `54` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **Terminal-Bench-Science 0.1-AA** | `harbor-framework/terminal-bench-science@v0.1.0 (Harbor + Docker)` | `UP` | `18.1` | `1.4` | `0.5` | `5.2` | `21.4` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Agents** | **Agents' Last Exam (ALE v1.1)** | `agents-last-exam/agents-last-exam` | `UP` | `39.7` | `20.7` | `24.8` | `28.9` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Coding** | **DeepSWE v1.1** | `datacurve-ai/deep-swe + datacurve/deep-swe (113 tasks, Harbor + Docker)` | `UP` | `74.1` | `48.2` | `49.1` | `63.0` | `70.0` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Coding** | **FrontierCode-AA 2.0** | `yangning10000/FrontierCode2.0 (verify provenance vs AA private split)` | `EGO_POP_WATCH` | `26.2` | `15.1` | `14.9` | `16.1` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Coding** | **Terminal-Bench 4.1-AA** | `harbor-framework/terminal-bench@v4.1.0 (Harbor + Docker)` | `UP` | `34.9` | `5.6` | `5.6` | `21.2` | `41.9` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multimodal** | **OSWorld v2.1** | `xlang-ai/OSWorld (Docker/VM sandbox)` | `EGO_POP_WATCH` | `32.1` | `10.0` | `22.4` | `17.2` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multimodal** | **ScreenSpot Pro (orig / +Python)** | `TIGER-Lab/ScreenSpot-Pro (gated=False)` | `EGO_POP_WATCH` | `72.6 / 83.9` | `76.5 / 87.7` | `60.2 / 43.3` | `70.0 / 71.4` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multimodal** | **Chartography (orig / +Python)** | `surgeai/Chartography-v1.1` | `EGO_POP_WATCH` | `29.8 / 78.0` | `22.1 / 72.5` | `14.5 / 51.2` | `20.5 / 67.7` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multimodal** | **VideoMME v2** | `lmms-eval/Video-MME` | `EGO_POP_WATCH` | `66.0` | `56.6` | `61.1` | `62.8` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multilingual** | **Omnilingual GAIA (en / non-en)** | `facebook/omnilingual-gaia2` | `EGO_POP_WATCH` | `84.0 / 73.0` | `72.2 / 59.0` | `72.2 / 61.3` | `78.3 / 63.9` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Multilingual** | **Multiloko w/ search (avg EM / gap EM ↓)** | `facebook/multiloko` | `EGO_POP_WATCH` | `74.9 / 46.4` | `73.1 / 49.2` | `60.7 / 68.8` | `46.3 / 66.0` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Reasoning** | **HLE Diamond-AA** | `cais/hle (gated=auto)` | `EGO_POP_WATCH` | `24.7` | `15.2` | `15.3` | `11.1` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Reasoning** | **AA-Omniscience v1.1** | `ArtificialAnalysis/AA-Omniscience-Public-v1.1` | `STRONG_UP` | `-5.9` | `-9.0` | `-6.0` | `2.0` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Reasoning** | **MLCR-AA** | `Wisedocs-AI/medical-long-context-reasoning + Wisedocs/mlcr-dataset` | `STRONG_UP` | `23.3` | `-` | `22.8` | `5.6` | `20.6` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |
| **Security & Privacy** | **Siren AgentDojo (`attack ↓ / benign ↑`)** | `ethz-spylab/agentdojo` | `STRONG_UP` | `1.3 / 95.9` | `5.0 / 92.4` | `4.6 / 96.8` | `6.5 / 95.6` | `-` | `PENDING` | `PENDING` | `PENDING` | `PENDING` | `PENDING` |

### Beat-for-Beat Stretch Test (`@alexandr_wang` Launch Thread `2134033542409601057`)

We match every beat of Meta's 3-tweet Muse Glimmer 1.5 release thread head-to-head on frozen unmodified open weights (**zero retraining**), explicitly disclosing every non-weight subspace, bridge, and tool in `Omnitron Pre-Alpha`:

1. **Beat 1 (`2134033542409601057`): 18-Benchmark x 5-Model Paired Matrix (`Stock` vs. `Omnitron Pre-Alpha`):** Includes our full frozen-trunk **Eyes** (closed-form multimodal bridges + deterministic Python crop/zoom), **Ears** (speaker-centered acoustic/prosody bridges), **Mouth** (Verified Ledger commit-or-keep tool outbox), **Memory/Routing** (Hybrid `INGSTAT1` + Structured PVS), and **G1 Socket Cleaving**, with zero weight retraining and full component disclosure per run.
2. **Beat 2 (`2134033545391681651`): Score vs. Output Tokens Pareto Frontier + Single-GPU `24/32/96 GB` & `1M+` Context Matrix:** Every score is plotted directly against **Total Output Tokens Used** and **Metered GPU Joules** (so brute-force retry spam cannot hide behind accuracy), alongside a `24 GB / 32 GB / 96 GB` single-GPU deployment table separating **pure-VRAM** from **NVMe-tiered persistence** (`Thermal-KV` / `INGSTAT1`) explicitly.
3. **Beat 3 (`2134033548860620803`): Local Runtime Head-to-Head (`atlas-ingine` vs. `muse-inference` + `DFlash-2`):** Same-GPU scored-window `tok/s`, `tok/s/W`, peak VRAM MiB, and reproducible 3-line local CLI startup.

### Hard Anti-Cheating & Statistical Rules

1. **Unconditional denominators:** Every task (`passed / total_tasks`, including timeouts, sandbox crashes, and empty outputs) stays in the denominator.
2. **Paired statistical inference:** Exact two-sided McNemar test on paired `(Stock, Omnitron Pre-Alpha)` outcomes per model and benchmark (`paired_2x5_factorial_small_middle_big_stock_vs_omnitron_pre_alpha`), Wilson 95% CIs, metered GPU energy (`Wh`), wall-clock time, and `$ / verified solve`.
3. **Honest split provenance:** Public subsets (`AA-Briefcase-Lite`, `AA-Omniscience-Public-v1.1`, `sleepyheeler/GDP.pdf` held-out test split) are never conflated with private Artificial Analysis held-out leaderboards.
4. **Append-only unseal:** Every sealed shard (`0444`, `SHA256SUMS.txt`) is pushed append-only directly to this repository, recording wins, ties, nulls, and kills alike.

### Verify Pre-Registration Offline

```sh
python3 verify_prereg.py && sha256sum -c SHA256SUMS.txt
```
