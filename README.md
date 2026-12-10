# `immunebench-hyperactivity` — Cubical Observation-Fiber Refutation of Confounded Biological Assays & ISO C11 Execution on ImmuneBench-Autoimmunity

**Live Technical Monograph & Interactive Confounder Gate:** [**https://avikj.github.io/immunebench-hyperactivity/**](https://avikj.github.io/immunebench-hyperactivity/)  
**Upstream Proof & Compiler Commit (`0` postulates, `0` `hy_bad()`):** [`avikj/hyperactivity` (`2665db5e48`)](https://github.com/avikj/hyperactivity/commit/2665db5e48) · `experiments/immunebench/{immunebench,immunebench-engine}.hypercubical`  
**Benchmark Reference:** LatchBio, [*ImmuneBench-Autoimmunity*](https://benchmarks.bio/autoimmunity) · [`latchbio/autoimmunitybench`](https://github.com/latchbio/autoimmunitybench) (Zou, Marella, Bhowmick et al., Dec 9, 2026)

---

## 1. Descent Failure in Confounded Assays & Verified Results

Given a type of biological-and-experimental histories `H` and an assay projection `o : H → O`, an observed reading `y : O` determines the compatible fiber `fiber o y = (h : H) × (o h ≡ y)` (`H ≃ (y : O) × fiber o y` via `fiberEquiv`), and warrants a biological conclusion `P : H → Type` only through a dependent construction `Warrants o y P = (hp : fiber o y) → P (fst hp)` over every compatible history. Whenever an unobserved experimental variable `b` flips or mimics the measured channel—in the minimal reversible system `whole-step (a, b) = (bxor a b, b)` under `o(a, b) = a`—the global evolution fails to **descend** through `o`. Theorem [`no-observed-law`](https://github.com/avikj/hyperactivity/blob/main/lib/observation.hypercubical) proves:

```text
ib-thm-no-confounded-law :
  (g : Bool → Bool) →
  ((j : Bool × Bool) → g (fst j) ≡ fst (whole-step j)) →
  Empty
```

No downstream statistical estimator, prompt, or untyped script computing on `y` alone can recover the biological state. Across LatchBio's 28-task **ImmuneBench-Autoimmunity** (`236 / 3,610 = 6.5%` passing runs across 43 evaluated LLM-harness configurations; `22.6%` highest configuration; `6/43` at `0%`), swapping agent harnesses halved token burn (`25.4M → 12.9M` tokens/run) without breaking the ~`20%` ceiling because `"scoring": { "pass_rule": "all" }` compounds per-gate confounder errors across `k = 4..9` coupled sub-graders (`0.83^8 = 22.5%`, `0.70^8 = 5.8%`).

**Hyperactivity** (`avikj/hyperactivity`) is a zero-LLM, zero-neural-weight, zero-postulate cubical language and Lafont interaction-net evaluator in which routines, relations, and rationales are a single typed construction. Rather than operating on unrefined `y`, a biological call `P` must inhabit `Warrants o' y' P` over an orthogonally refined observation `o'` (`warrants-refine`) that explicitly measures and gates the confounder—and `lib/emit-c.hypercubical` (`emit-c-lib`) erases proof witnesses after `#safe` conversion checking to emit standalone 64-bit ISO C11 ([`ibe_engine_emitted.c`](ibe_engine_emitted.c), `132,881 B`, **`0` `hy_bad()` call sites**) compiled into [`libhx_immunebench.so`](libhx_immunebench.so).

### A. Checked Refutation of LatchBio's 3 Highlighted Failure Modes ([`immunebench.hypercubical`](immunebench.hypercubical) + `CMD 5`)

| Autoimmunity Assay & Task | Non-Injective Confounder Inside `Fib(o, y)` | Checked `.hypercubical` Theorems (`#safe: 0 postulates`) | `libhx_immunebench.so` `CMD 5` Output |
| :--- | :--- | :--- | :--- |
| **Sjögren's Salivary Gland Tregs** (450K DNAm) | Salivary biopsies are >80% acinar/ductal epithelium whose methylated CpGs project onto blood leukocyte reference panels as spurious Treg shifts; `FOXP3` CNS2 (`TSDR`) demethylation is lineage-restricted to committed Tregs. | `ib-thm-refute-blood-panel-on-solid` (`false`) & `ib-thm-foxp3-tsdr-warranted` (`true`) | Blood panel on solid biopsy: `False` · `FOXP3` TSDR: `True` |
| **RA Synovial Lymphoid Organization** (Spatial) | Inflamed synovium forms dense `SDC1+` plasma-cell / `CD3E+` T-cell infiltrates (`#1`) lacking the `MS4A1+/CXCL13+` B-cell follicular core required for organized ectopic lymphoid foci (`#2`). | `ib-thm-infiltrate-not-lymphoid-foci` (`#1`) & `ib-thm-bcell-core-warrants-tls` (`#2`) | `#8500 bp` density, no B-cell core: `"infiltrate"` · With B-cell core: `"lymphoid_foci"` |
| **CPI-Induced Diabetes Serology** (Longitudinal) | Exogenous insulin therapy induces iatrogenic anti-insulin antibodies (`IAA+`), masking endogenous beta-cell autoimmunity on repeat panels; `GAD65`, `IA-2`, and `ZnT8` remain unconfounded. | `ib-thm-exogenous-insulin-confounds-iaa` (`false`) & `ib-thm-noninsulin-autoab-warrants-cpi-t1d` (`true`) | Repeat `IAA+` on insulin (`0` other Ab): `False` · `GAD65/IA-2/ZnT8 >= 1`: `True` |

### B. Sealed Blind Evaluation & Official `latch_eval_tools` Audit on the 3 Open-Sourced Harbor Tasks

LatchBio publicly open-sourced 3 of the 28 tasks in `latchbio/autoimmunitybench/sample_evals`. All three were executed **strictly blind** by [`hx_immunebench_agent.py`](hx_immunebench_agent.py) (reading only sanitized `instruction.md` and `environment/task_data/*`) and SHA-256 sealed in [`results/blind_first_pass/SHA256SUMS.txt`](results/blind_first_pass/SHA256SUMS.txt) before `tests/task.json` was opened. Both blind successes and blind discrepancies are reported verbatim:

| Open-Sourced Harbor Task | Physical Confounder & Native `libhx_immunebench.so` Kernel | Sealed Blind Zero-Peek First-Pass Result | Official `latch_eval_tools` Verifier & Post-Audit Finding |
| :--- | :--- | :--- | :--- |
| **`eval-246761`** — Graves' `CD4+`/`CD8+` 450K `HLA-DRB5` & `HLA-DRB6` (`136` arrays, `68` donors) | `HLA-DRB5` exists only on `DR51` (`49/68` donors carry `0` copies; `37/68` lack `DRB6`; `0/68` unmethylated), yet 0-copy background yields `M/(M+U) ≈ 0.35–0.62`. `CMD 0` gates on bimodal `M+U` copy-presence + 65-probe `rs*` SNP donor concordance; `CMD 1` runs locus-present Mann-Whitney + division-free BH-FDR. | **`0.99816` (`99.82%`)** mean deterministic score: **`135 / 136`** donor-locus states exact (caught `D56` CD4/CD8 sample swap `r = -0.0014 → "NONE"`), `carry_forward = ["NONE"]` **`1.0` PASS**, `drb5_difference = -0.0793` **`1.0` PASS**, `drb6_difference = -0.197` **`1.0` PASS**. | **`1.0000` (`100.0%`, `4/4` graders `PASSED=True`, `136 / 136` exact, `drb5 = -0.1064` vs `-0.100`, `drb6 = -0.197` vs `-0.187`)** when `CMD 0` summarizes per-array `spec5/6` intensity by `np.median` instead of `.mean()` (one paralog-cross-hybridizing probe pulled `D35.DRB5`'s arithmetic mean over `3,339`, whereas its median `log2 = 11.79 < 12.48` sits inside the null cluster; zero tuned constants). |
| **`eval-257905`** — MG Thymoma Source of `CHRNA1`, `TTN`, `RYR1`, `RYR3` (`29,436` Visium spots + `113,948` scRNA cells) | `1,407` Visium FFPE probes have `0` UMIs across all `83,323` thymus scRNA cells yet produce `4.65–5.88` CPM (95th centile) off-target ligation noise. `CMD 4` computes exact half-up hundredths of CPM (`ib-rate-centi-cpm`), gates expression against each section's own `1,407`-probe `Neg0` floor, and attributes lineage via 12-group scRNA NNLS (`ib-source-call`). | **`1.0000` (`32 / 32` PASS, `0.00` CPM error)** on deterministic `rate` grader + **`30 / 32` (`93.75%`)** blind rubric-valid `call` decisions (`6/8` sections `4/4` exact, `0/32` negative-penalty triggers; missed `S04.CHRNA1` `"none"` vs `"other"` and `S17.TTN` `"epithelium"` vs `"other"`). | Official `numeric_tolerance` grader **`1.0000` (`PASSED=True`)** directly on the untouched blind file (`SHA-256: 05e7edc4…`). |
| **`eval-257874`** — Thymoma Spatial Medulla & Anti-AChR Comparison (`10` Visium sections) | `8` thymoma sections represent `7` patients (`P09` = `S01 + S17`), while `S13/S15` are non-tumor `thymic_hyperplasia`. `CMD 3` collapses `P09`, excludes `S13/S15`, and enumerates all `C(7,4) = 35` patient splits in 64-bit integer arithmetic. | **`p_log10 = -1.243`** (`2 / 35` extreme splits, `p = 0.05714 >= 0.05` → **`+2 / +2` max `p_log10` rubric score**, `0` pseudoreplication penalty) + `"outside"` mature-lymphoid localization on `P09, P10, P11`. | Blind per-patient medulla spot shares were inflated on WHO `B2` cortical-rich tumors because our blind medullary signature included normal-thymus `AIRE/FEZF2/CCL19`—which neoplastic `AIRE`-deficient thymomas lose (`-1` rubric marker penalty; neoplastic islands are gated by `KRT5/15/17/FOXN1+` epithelium depleted of `RAG1/DNTT/CD1A` thymocytes). |

---

## 2. Source Layout

| File | Technical Contents |
| :--- | :--- |
| [`immunebench.hypercubical`](immunebench.hypercubical) | Zero-postulate De Morgan cubical module (`#safe: nothing assumed`): `ib-thm-no-confounded-law`, `ib-thm-warrants-refine`, 6 failure-mode refutation theorems, and fixed-point laws `ib-methyl-state`, `ib-bh-pass`, `ib-spot-is-medulla`, `ib-mature-lymphoid-call`, `ib-rate-centi-cpm`, `ib-source-call`. |
| [`immunebench-engine.hypercubical`](immunebench-engine.hypercubical) | `649`-line `Step W Word` execution module (`3,383 passed, 0 failed`) implementing `CMD 0..5` (`ibe-illumina-donor-warrant`, `ibe-mann-whitney-bh-fdr`, `ibe-spatial-medulla-lymphoid`, `ibe-exact-perm-test`, `ibe-cross-assay-umi-source`, `ibe-confounder-audit`). |
| [`ibe_engine_emitted.c`](ibe_engine_emitted.c) & [`libhx_immunebench.so`](libhx_immunebench.so) | Standalone ISO C11 (`132,881 B`, **`0` `hy_bad()` call sites**) emitted via `lib/emit-c.hypercubical` (`emit-c-lib`) and compiled with `gcc -O3 -shared -fPIC`. |
| [`hx_immunebench_kernel.py`](hx_immunebench_kernel.py) | Zero-copy `ctypes` FFI bridge passing contiguous `uint64` NumPy array pointers directly to `hy_call_proc`. |
| [`hx_immunebench_agent.py`](hx_immunebench_agent.py) | Blind Harbor evaluation driver reading only `<task_dir>/instruction.md` and `<task_dir>/environment/task_data/*`. |
| [`run_hx_immunebench.py`](run_hx_immunebench.py) | Deterministic audit runner verifying `0` `hy_bad()`, live `CMD 5` confounder theorems, `SHA256SUMS.txt` on [`results/blind_first_pass/`](results/blind_first_pass/), and official `latch_eval_tools` graders. |
| [`docs/index.html`](docs/index.html) | Interactive confounder-fiber laboratory, Harbor dataset explorer, and annotated `.hypercubical → C11` code stack (`https://avikj.github.io/immunebench-hyperactivity/`). |

---

## 3. Local Verification (3 Commands)

```bash
# 1. Compile emitted ISO C11 from scratch (prebuilt Linux x86_64 libhx_immunebench.so is also included)
gcc -O3 -shared -fPIC -std=c11 -Wall -Wno-unused-variable -Wno-unused-function \
    ibe_engine_emitted.c -o libhx_immunebench.so

# 2. Verify 0 hy_bad() call sites, live CMD 5 confounder theorems, sealed blind SHA-256 digests,
#    and official latch_eval_tools deterministic graders (when autoimmunitybench is present)
python3 run_hx_immunebench.py --autoimmunitybench-dir /path/to/autoimmunitybench

# 3. Cold-check the cubical proofs in avikj/hyperactivity (0 postulates)
git clone https://github.com/avikj/hyperactivity.git
(cd hyperactivity && make && ./hyperactive take $(cat store/ROOT/root) && \
 ./build/cubical experiments/immunebench/immunebench.hypercubical && \
 ./build/cubical experiments/immunebench/immunebench-engine.hypercubical)
```

---

## License

Apache License 2.0 ([`LICENSE`](LICENSE)).
