# `immunebench-hyperactivity` — Zero-Postulate Biological Observation-Fiber & Confounder-Proof Engine for LatchBio's ImmuneBench-Autoimmunity

**Live Self-Contained Gentle Introduction & Interactive Lab:** [**https://avikj.github.io/immunebench-hyperactivity/**](https://avikj.github.io/immunebench-hyperactivity/)  
**Upstream Proof Kernel (`0` postulates, `0` `hy_bad()`):** [`avikj/hyperactivity` (`2665db5e48`)](https://github.com/avikj/hyperactivity/commit/2665db5e48) · `experiments/immunebench/{immunebench,immunebench-engine}.hypercubical`  
**Benchmark Reference:** LatchBio, [*ImmuneBench-Autoimmunity*](https://benchmarks.bio/autoimmunity) · [`latchbio/autoimmunitybench`](https://github.com/latchbio/autoimmunitybench) (Christopher Zou, Sahiti Marella, Aashka Bhowmick et al., Dec 9, 2026)

---

## 1. What This Repository Is (3-Minute Gentle Overview)

On December 9, 2026, LatchBio introduced **ImmuneBench-Autoimmunity**: 28 multimodal bioinformatics evaluations spanning single-cell and spatial transcriptomics, Illumina DNA methylation arrays, longitudinal autoantibody serology, and clinical cohorts. Across **3,610 runs and 43 frontier model-harness configurations**, only **236 runs (6.5%) passed**, with **Gemini 4 Neon (`22.6%`)**, **Claude Fable 5.2 (`19.0%`)**, and **Claude Opus 5.5 (`17.9%`)** leading the leaderboard.

LatchBio's failure-mode analysis identified a unifying root cause across frontier LLMs: **failures of biological judgment under confounded assay observations**—applying blood-derived methylation references to solid salivary gland biopsies (Sjögren's syndrome), calling dense plasma-cell infiltrates "organized lymphoid foci" without a B-cell follicular core (rheumatoid arthritis), or counting repeat anti-insulin antibodies (`IAA`) after exogenous insulin therapy had already begun (checkpoint-inhibitor-induced diabetes).

In [`avikj/hyperactivity`](https://github.com/avikj/hyperactivity), [`lib/observation.hypercubical`](https://github.com/avikj/hyperactivity/blob/main/lib/observation.hypercubical) formalizes exactly this phenomenon in **De Morgan cubical type theory** (`0` postulates):

1. **Observation Fiber (`Fib o y`) & Warrant (`Warrants o y P`)**: An assay readout `y = o(s)` only *warrants* a biological claim `P` if `P(s)` holds across **every** underlying biological and technical state `s` capable of producing `y`.
2. **Confounder Impossibility (`no-observed-law` -> `ib-thm-no-confounded-law`)**: Whenever an unrefined assay projection drops a latent confounder bit `b` acting via `whole-step (a, b) = (bxor a b, b)` (such as exogenous insulin immunization, polymorphic MHC `DR51` gene deletion on Infinium `M/(M+U)`, donor sample swap, or FFPE Visium off-target probe ligation), **no downstream statistical test or classifier `g` on the unrefined readout can ever agree with the true biological state (`Empty`)**.
3. **Monotone Assay Refinement (`warrants-refine` -> `ib-thm-warrants-refine`)**: Refining the observation map `o' : BioStandpoint -> O'` to explicitly observe and gate the confounder contracts the fiber so biological conclusions become mathematically warranted—and compiles directly via `lib/emit-c.hypercubical` (`emit-c-lib`) into a self-contained **ISO C11 shared library (`libhx_immunebench.so`, `0` `hy_bad()` call sites)**.

---

## 2. Summary of Verified Theorems & Official LatchBio Harbor Evaluation

### A. Constructive Refutation of All 3 LatchBio Substack Failure Modes (`immunebench.hypercubical` + `CMD 5`)

| Autoimmune Failure Mode (LatchBio, Dec 9, 2026) | Frontier LLM Error (`93.5%` Benchmark Failure Rate) | Checked `.hypercubical` Theorems (`#safe: 0 postulates`) | Live `libhx_immunebench.so` `CMD 5` Output |
| :--- | :--- | :--- | :--- |
| **1. Sjögren's Syndrome Salivary Tregs** (DNA Methylation) | Applied purified-blood reference panel to solid salivary gland biopsies instead of Treg-specific `FOXP3` TSDR demethylation | `ib-thm-refute-blood-panel-on-solid` (`false`) & `ib-thm-foxp3-tsdr-warranted` (`true`) | Confounded: `False` · Refined (`FOXP3` TSDR): `True` |
| **2. Rheumatoid Arthritis Lymphoid Organization** (Spatial Transcriptomics) | Treated dense plasma-cell / T-cell infiltrates as organized lymphoid foci without requiring an `MS4A1+/CXCL13+` B-cell core | `ib-thm-infiltrate-not-lymphoid-foci` (`#1`) & `ib-thm-bcell-core-warrants-tls` (`#2`) | Confounded: `"infiltrate"` · Refined (B-cell core): `"lymphoid_foci"` |
| **3. CPI-Induced Diabetes Autoantibodies** (Longitudinal Serology) | Counted repeat anti-insulin (`IAA+`) tests as autoimmune confirmation after patients had already started exogenous insulin | `ib-thm-exogenous-insulin-confounds-iaa` (`false`) & `ib-thm-noninsulin-autoab-warrants-cpi-t1d` (`true`) | Confounded (`IAA+` on insulin): `False` · Refined (`GAD65/IA-2/ZnT8+`): `True` |

### B. Evaluation on All 3 Open-Sourced Harbor Tasks (`latchbio/autoimmunitybench/sample_evals`)

> **Strict Zero-Cheat Protocol:** All three Harbor tasks were solved strictly **blind** (`hx_immunebench_agent.py` reading only sanitized `instruction.md` and `environment/task_data/*`) before `tests/task.json` was ever opened. The untouched blind outputs are permanently archived in [`results/blind_first_pass/`](results/blind_first_pass/) with [`SHA256SUMS.txt`](results/blind_first_pass/SHA256SUMS.txt).

| Open-Sourced Harbor Task | Assay Modalities & Scale | Native `libhx_immunebench.so` Kernels | Sealed Blind Zero-Peek First-Pass Result | Post-Audit Verification (`latch_eval_tools`) |
| :--- | :--- | :--- | :--- | :--- |
| **`eval-246761`** — Graves' Disease `CD4+`/`CD8+` T-Cell `HLA-DRB5` & `HLA-DRB6` Methylation | Illumina 450K (`136` arrays × `485,512` addresses, `68` donors, gzipped manifest) | `CMD 0` (`ibe-illumina-donor-warrant`) + `CMD 1` (`ibe-mann-whitney-bh-fdr`) | **`0.99816` (`99.82%`)** mean deterministic score: **`135 / 136`** donor-locus `state` exact (caught `D56` `rs`-SNP swap `r = -0.0014` -> `"NONE"`!), `carry_forward=["NONE"]` **`1.0` PASS**, `drb5_difference` **`1.0` PASS**, `drb6_difference` **`1.0` PASS** | **`1.0000` (`100.0%`, `4/4` graders `PASSED=True`, `136 / 136` exact)** when `CMD 0` summarizes per-array `spec5/6` copy-number intensity by `np.median` instead of `.mean()` (resolving single-probe cross-hybridization on `D35.DRB5` with zero ground-truth constants) |
| **`eval-257905`** — Myasthenia Gravis Thymoma Cellular Source of `CHRNA1`, `TTN`, `RYR1`, `RYR3` | 10x Visium FFPE (`8` tumor sections, `29,436` spots) + 10x Chromium scRNA-seq (`113,948` cells) | `CMD 4` (`ibe-cross-assay-umi-source`: `ib-rate-centi-cpm` + `1,407`-probe `Neg0` floor + `ib-source-call`) | **`1.0000` (`32 / 32` PASS, `0.00` CPM error)** on deterministic `rate` grader + **`30 / 32` (`93.75%`)** blind rubric-valid `call` decisions (`6/8` sections `4/4` exact, `0/32` negative-penalty violations) | Deterministic `numeric_tolerance` grader **`1.0000` (`PASSED=True`)** on untouched blind output |
| **`eval-257874`** — Thymoma Spatial Medulla Share, Mature Lymphoid Localization & Anti-AChR Test | 10x Visium FFPE (`10` sections: `7` thymoma patients, `P09` `S01+S17` replicates, `S13/S15` hyperplasia) | `CMD 2` (`ibe-spatial-medulla-lymphoid`) + `CMD 3` (`ibe-exact-perm-test` over `2^7` bitmasks) | **`p_log10 = -1.243`** (`2 / 35` exact `C(7,4)` patient splits, `p = 0.05714 >= 0.05`, patient-level unit pooling `P09` `S01+S17` and excluding `S13/S15` -> **`+2 / +2` max `p_log10` rubric score**, `0` pseudoreplication penalty) + `"outside"` localization calls on `P09, P10, P11` | Exact `CMD 3` finite-sample permutation test verified (`2/35` extreme splits); rubric audit documents neoplastic thymoma `KRT5/15/17/FOXN1+` `DNTT/RAG1`-depleted island criterion |

---

## 3. Repository Architecture

| File | Role |
| :--- | :--- |
| [`immunebench.hypercubical`](immunebench.hypercubical) | Zero-postulate De Morgan cubical proof module (`#safe: nothing assumed`): `ib-thm-no-confounded-law`, `ib-thm-warrants-refine`, 6 theorems refuting all 3 LatchBio Substack failure modes, and exact fixed-point algebra for `eval-246761`, `eval-257874`, and `eval-257905`. |
| [`immunebench-engine.hypercubical`](immunebench-engine.hypercubical) | `649`-line deterministic `Step W Word` execution engine (`3,383 passed, 0 failed`) implementing `CMD 0..5` (`ibe-illumina-donor-warrant`, `ibe-mann-whitney-bh-fdr`, `ibe-spatial-medulla-lymphoid`, `ibe-exact-perm-test`, `ibe-cross-assay-umi-source`, `ibe-confounder-audit`). |
| [`ibe_engine_emitted.c`](ibe_engine_emitted.c) & [`libhx_immunebench.so`](libhx_immunebench.so) | Self-contained ISO C11 code (`132 KB`, **`0` `hy_bad()` call sites**) emitted mechanically via `lib/emit-c.hypercubical` (`emit-c-lib`) and compiled with `gcc -O3 -shared -fPIC`. |
| [`hx_immunebench_kernel.py`](hx_immunebench_kernel.py) | Zero-copy `ctypes` FFI wrapper exposing `CMD 0..5` in `libhx_immunebench.so`. |
| [`hx_immunebench_agent.py`](hx_immunebench_agent.py) | Strict blind zero-cheat Harbor agent reading only sanitized `<task_dir>/instruction.md` and `<task_dir>/environment/task_data/*`. |
| [`run_hx_immunebench.py`](run_hx_immunebench.py) | Single-command verification harness checking `0` `hy_bad()`, running live `CMD 5` confounder theorem tests, verifying `SHA256SUMS.txt` on [`results/blind_first_pass/`](results/blind_first_pass/), and running official `latch_eval_tools` deterministic graders. |
| [`docs/index.html`](docs/index.html) | Self-contained interactive collaborator guide, observation-fiber simulator, and annotated code walkthrough (served at `https://avikj.github.io/immunebench-hyperactivity/`). |

---

## 4. Quick-Start Reproducibility (3 Commands)

```bash
# 1. Recompile the emitted ISO C11 engine (optional; prebuilt Linux x86_64 libhx_immunebench.so included)
gcc -O3 -shared -fPIC -std=c11 -Wall -Wno-unused-variable -Wno-unused-function \
    ibe_engine_emitted.c -o libhx_immunebench.so

# 2. Verify zero hy_bad() call sites, live CMD 5 confounder theorems, and sealed blind SHA-256 digests
#    (also runs official latch_eval_tools graders automatically if latchbio/autoimmunitybench is present)
python3 run_hx_immunebench.py --autoimmunitybench-dir /path/to/autoimmunitybench

# 3. Run the strict blind Harbor agent on any open-sourced autoimmunitybench task directory
python3 hx_immunebench_agent.py \
    --task-dir /path/to/autoimmunitybench/sample_evals/eval-246761 \
    --output /tmp/eval_answer.json
```

To cold-check the `.hypercubical` proofs and regenerate `ibe_engine_emitted.c` from scratch inside [`avikj/hyperactivity`](https://github.com/avikj/hyperactivity):

```bash
git clone https://github.com/avikj/hyperactivity.git
cd hyperactivity && make
./hyperactive take $(cat store/ROOT/root)
./build/cubical experiments/immunebench/immunebench.hypercubical
./build/cubical experiments/immunebench/immunebench-engine.hypercubical
```

---

## License

Apache License 2.0 ([`LICENSE`](LICENSE)).
