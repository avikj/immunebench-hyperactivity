#!/usr/bin/env python3
"""
hx_immunebench_kernel.py — Zero-Copy ctypes FFI Bridge to `libhx_immunebench.so`

Connects LatchBio's ImmuneBench-Autoimmunity directly to the conversion-checked `.hypercubical`
engine `experiments/immunebench/immunebench-engine.hypercubical` (`0` postulates, lowered via
`lib/emit-c.hypercubical` `emit-c-lib` into ISO C11 `ibe_engine_emitted.c` -> `libhx_immunebench.so`
with `0` `hy_bad()` call sites):

  * CMD 0 (`ibe-illumina-donor-warrant`):
      Infinium 450K `M`/`U` BeadChip array reducer over manifest CpGs (`HLA-DRB5` & `HLA-DRB6`),
      enforcing `rs`-SNP donor genotype concordance and locus copy-number presence (`ib-methyl-state`),
      and computing `GD` vs `control` called-donor share counts.
  * CMD 1 (`ibe-mann-whitney-bh-fdr`):
      Exact pairwise Mann-Whitney `2U` rank-sum kernel + two-sided normal-tail `pMicro` estimator +
      division-free Benjamini-Hochberg step-up FDR contraction (`ib-bh-pass`, `FDR < 0.05`).
  * CMD 2 (`ibe-spatial-medulla-lymphoid`):
      Visium spatial spot compartment classifier (`ib-spot-is-medulla`: separating intraparenchymal
      medullary islands from immature `DP` cortex and `COL1A1+` perivascular stroma) + mature lymphoid
      localization kernel (`ib-mature-lymphoid-call`: exact `< 0.25%` `NONE` vs `>= 50%` `medulla` vs `outside`).
  * CMD 3 (`ibe-exact-perm-test`):
      Exact finite-sample `2^N` bitmask permutation test enumerating all `C(nPos + nNeg, nPos)` patient
      splits inside `.hypercubical` to compute exact two-sided permutation p-value numerator and denominator.
  * CMD 4 (`ibe-cross-assay-umi-source`):
      Exact 64-bit integer UMI-per-million accumulator (`ib-rate-centi-cpm`) + empirical 1,407-probe `Neg0`
      FFPE Visium probe-ligation background exceedance counter + compartment-stratified epithelial vs
      non-epithelial cellular source classifier (`ib-source-call`).
  * CMD 5 (`ibe-confounder-audit`):
      Live 3-domain biological confounder gate evaluating `ib-sjogren-treg-warranted`, `ib-ra-tls-call`,
      and `ib-cpi-autoimmune-confirmed` on the three LatchBio Substack frontier failure modes.
"""

from __future__ import annotations

import ctypes
import os
from typing import Dict, List, Sequence, Tuple

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LIBHX_IMMUNEBENCH_SO = os.environ.get(
    "LIBHX_IMMUNEBENCH_SO", os.path.join(HERE, "libhx_immunebench.so")
)

METHYL_CODE_TO_STR: Dict[int, str] = {
    0: "NONE",
    1: "unmethylated",
    2: "methylated",
}

LYMPHOID_CODE_TO_STR: Dict[int, str] = {
    0: "NONE",
    1: "outside",
    2: "medulla",
}

SOURCE_CODE_TO_STR: Dict[int, str] = {
    0: "none",
    1: "other",
    2: "epithelium",
}

RA_TLS_CODE_TO_STR: Dict[int, str] = {
    0: "uninflamed",
    1: "infiltrate",
    2: "lymphoid_foci",
}


class HxImmuneBenchKernel:
    """Direct FFI wrapper around `hy_call_proc(const uint64_t *a)` in `libhx_immunebench.so`."""

    def __init__(self, so_path: str = LIBHX_IMMUNEBENCH_SO) -> None:
        if not os.path.isfile(so_path):
            raise FileNotFoundError(f"libhx_immunebench.so not found at {so_path}")
        self.so_path = so_path
        self._lib = ctypes.CDLL(so_path)
        self._call_proc = self._lib.hy_call_proc
        self._call_proc.argtypes = [ctypes.POINTER(ctypes.c_uint64)]
        self._call_proc.restype = ctypes.c_uint64

    def _invoke(self, cmd_words: Sequence[int]) -> int:
        cmd_buf = np.asarray(cmd_words, dtype=np.uint64)
        arg_arr = (ctypes.c_uint64 * 1)(int(cmd_buf.ctypes.data))
        return int(self._call_proc(arg_arr))

    def cmd0_illumina_donor_warrant(
        self,
        m_mat: np.ndarray,
        u_mat: np.ndarray,
        probe_flags: np.ndarray,
        array_donor_idx: np.ndarray,
        donor_concordant: np.ndarray,
        donor_is_gd: np.ndarray,
        spec5_thresh: int,
        spec6_thresh: int,
    ) -> Dict[str, object]:
        """Executes CMD 0 (`ibe-illumina-donor-warrant`) across `n_arrays x n_probes`."""
        m_u64 = np.ascontiguousarray(m_mat, dtype=np.uint64)
        u_u64 = np.ascontiguousarray(u_mat, dtype=np.uint64)
        n_arrays, n_probes = m_u64.shape
        n_donors = int(len(donor_concordant))

        flags_u64 = np.ascontiguousarray(probe_flags, dtype=np.uint64)
        arr_d_u64 = np.ascontiguousarray(array_donor_idx, dtype=np.uint64)
        conc_u64 = np.ascontiguousarray(donor_concordant, dtype=np.uint64)
        grp_u64 = np.ascontiguousarray(donor_is_gd, dtype=np.uint64)

        work_u64 = np.zeros(n_donors * 5, dtype=np.uint64)
        out_donors = np.zeros(n_donors * 4, dtype=np.uint64)
        out_sum = np.zeros(6, dtype=np.uint64)

        ret = self._invoke([
            0,
            n_arrays,
            n_probes,
            n_donors,
            int(m_u64.ctypes.data),
            int(u_u64.ctypes.data),
            int(flags_u64.ctypes.data),
            int(arr_d_u64.ctypes.data),
            int(conc_u64.ctypes.data),
            int(grp_u64.ctypes.data),
            int(spec5_thresh),
            int(spec6_thresh),
            int(work_u64.ctypes.data),
            int(out_donors.ctypes.data),
            int(out_sum.ctypes.data),
        ])

        donors_view = out_donors.reshape(n_donors, 4)
        gd_tot, ct_tot, gd5, ct5, gd6, ct6 = [int(x) for x in out_sum]
        drb5_diff = (gd5 / gd_tot) - (ct5 / ct_tot)
        drb6_diff = (gd6 / gd_tot) - (ct6 / ct_tot)
        return {
            "ret": ret,
            "donor_table": donors_view,
            "gd_total": gd_tot,
            "ctrl_total": ct_tot,
            "gd_drb5_pos": gd5,
            "ctrl_drb5_pos": ct5,
            "gd_drb6_pos": gd6,
            "ctrl_drb6_pos": ct6,
            "drb5_difference": drb5_diff,
            "drb6_difference": drb6_diff,
        }

    def cmd1_mann_whitney_bh_fdr(
        self,
        gd_vals_list: List[np.ndarray],
        ctrl_vals_list: List[np.ndarray],
        alpha_micro: int = 50000,
    ) -> Dict[str, object]:
        """Executes CMD 1 (`ibe-mann-whitney-bh-fdr`) across `n_probes` CpGs."""
        n_probes = len(gd_vals_list)
        max_stride = max(
            1,
            max((len(v) for v in gd_vals_list), default=1),
            max((len(v) for v in ctrl_vals_list), default=1),
        )
        gd_buf = np.zeros((n_probes, max_stride), dtype=np.uint64)
        ct_buf = np.zeros((n_probes, max_stride), dtype=np.uint64)
        gd_cnt = np.zeros(n_probes, dtype=np.uint64)
        ct_cnt = np.zeros(n_probes, dtype=np.uint64)

        for j in range(n_probes):
            gv = np.asarray(gd_vals_list[j], dtype=np.uint64)
            cv = np.asarray(ctrl_vals_list[j], dtype=np.uint64)
            gd_cnt[j] = len(gv)
            ct_cnt[j] = len(cv)
            if len(gv):
                gd_buf[j, : len(gv)] = gv
            if len(cv):
                ct_buf[j, : len(cv)] = cv

        out_u64 = np.zeros(n_probes * 3, dtype=np.uint64)
        n_hits = self._invoke([
            1,
            n_probes,
            max_stride,
            int(gd_buf.ctypes.data),
            int(ct_buf.ctypes.data),
            int(gd_cnt.ctypes.data),
            int(ct_cnt.ctypes.data),
            int(alpha_micro),
            int(out_u64.ctypes.data),
        ])
        view = out_u64.reshape(n_probes, 3)
        return {
            "n_hits": n_hits,
            "u2": view[:, 0].astype(int),
            "p_micro": view[:, 1].astype(int),
            "bh_pass": view[:, 2].astype(bool),
        }

    def cmd2_spatial_medulla_lymphoid(
        self,
        med_z_off: np.ndarray,
        cor_z_off: np.ndarray,
        pvs_z_off: np.ndarray,
        nb_med_dom: np.ndarray,
        b_core_bp: np.ndarray,
        mat_t_bp: np.ndarray,
        dp_cor_bp: np.ndarray,
        mtec_floor_off: int,
        b_thresh_bp: int,
        mat_t_thresh_bp: int,
        dp_ceil_bp: int,
    ) -> Dict[str, object]:
        """Executes CMD 2 (`ibe-spatial-medulla-lymphoid`) across `n_spots` in-tissue spots."""
        mz = np.ascontiguousarray(med_z_off, dtype=np.uint64)
        cz = np.ascontiguousarray(cor_z_off, dtype=np.uint64)
        pz = np.ascontiguousarray(pvs_z_off, dtype=np.uint64)
        nb = np.ascontiguousarray(nb_med_dom, dtype=np.uint64)
        bc = np.ascontiguousarray(b_core_bp, dtype=np.uint64)
        mt = np.ascontiguousarray(mat_t_bp, dtype=np.uint64)
        dp = np.ascontiguousarray(dp_cor_bp, dtype=np.uint64)
        n_spots = len(mz)
        out_u64 = np.zeros(8, dtype=np.uint64)

        call_code = self._invoke([
            2,
            n_spots,
            int(mz.ctypes.data),
            int(cz.ctypes.data),
            int(pz.ctypes.data),
            int(nb.ctypes.data),
            int(bc.ctypes.data),
            int(mt.ctypes.data),
            int(dp.ctypes.data),
            int(mtec_floor_off),
            int(b_thresh_bp),
            int(mat_t_thresh_bp),
            int(dp_ceil_bp),
            int(out_u64.ctypes.data),
        ])
        return {
            "medulla_spots": int(out_u64[0]),
            "total_spots": int(out_u64[1]),
            "medulla_pct": round(int(out_u64[2]) / 10000.0, 2),
            "medulla_pct_e4": int(out_u64[2]),
            "mature_lymphoid_spots": int(out_u64[3]),
            "mature_in_medulla_self": int(out_u64[4]),
            "mature_in_medulla_nb": int(out_u64[5]),
            "call_self": LYMPHOID_CODE_TO_STR[int(out_u64[6])],
            "call_nb": LYMPHOID_CODE_TO_STR[int(out_u64[7])],
            "call": LYMPHOID_CODE_TO_STR[call_code],
        }

    def cmd3_exact_perm_test(
        self,
        patient_vals_e4: Sequence[int],
        is_positive_flags: Sequence[bool],
    ) -> Dict[str, object]:
        """Executes CMD 3 (`ibe-exact-perm-test`) over all `2^N` finite-sample masks."""
        vals_u64 = np.ascontiguousarray(patient_vals_e4, dtype=np.uint64)
        n_total = len(vals_u64)
        n_pos = sum(1 for b in is_positive_flags if b)
        obs_mask = 0
        for idx, b in enumerate(is_positive_flags):
            if b:
                obs_mask |= 1 << idx
        out_u64 = np.zeros(4, dtype=np.uint64)
        p_micro = self._invoke([
            3,
            n_total,
            n_pos,
            obs_mask,
            int(vals_u64.ctypes.data),
            int(out_u64.ctypes.data),
        ])
        ext_cnt = int(out_u64[1])
        tot_cnt = int(out_u64[2])
        p_exact = ext_cnt / max(tot_cnt, 1)
        return {
            "obs_diff": int(out_u64[0]),
            "extreme_splits": ext_cnt,
            "total_splits": tot_cnt,
            "p_micro": p_micro,
            "p_exact": p_exact,
        }

    def cmd4_cross_assay_umi_source(
        self,
        gene_counts: np.ndarray,
        spot_total_umi: np.ndarray,
        spot_flags: np.ndarray,
        neg0_rates_centi: np.ndarray,
        neg0_ge2_perm: np.ndarray,
        moran_pass_bit: int,
        nnls_epi_share_bp: int,
        sc_epi_prior_bit: int,
    ) -> Dict[str, object]:
        """Executes CMD 4 (`ibe-cross-assay-umi-source`) across a Visium section."""
        g_u64 = np.ascontiguousarray(gene_counts, dtype=np.uint64)
        u_u64 = np.ascontiguousarray(spot_total_umi, dtype=np.uint64)
        fl_u64 = np.ascontiguousarray(spot_flags, dtype=np.uint64)
        nr_u64 = np.ascontiguousarray(neg0_rates_centi, dtype=np.uint64)
        ng_u64 = np.ascontiguousarray(neg0_ge2_perm, dtype=np.uint64)
        out_u64 = np.zeros(13, dtype=np.uint64)

        call_code = self._invoke([
            4,
            len(g_u64),
            int(g_u64.ctypes.data),
            int(u_u64.ctypes.data),
            int(fl_u64.ctypes.data),
            len(nr_u64),
            int(nr_u64.ctypes.data),
            int(ng_u64.ctypes.data),
            int(moran_pass_bit),
            int(nnls_epi_share_bp),
            int(sc_epi_prior_bit),
            int(out_u64.ctypes.data),
        ])
        return {
            "rate_centi": int(out_u64[0]),
            "rate": round(int(out_u64[0]) / 100.0, 2),
            "gene_umi": int(out_u64[1]),
            "section_umi": int(out_u64[2]),
            "ge2_spots": int(out_u64[3]),
            "rate_epi_hi": round(int(out_u64[4]) / 100.0, 2),
            "rate_epi_lo": round(int(out_u64[5]) / 100.0, 2),
            "rate_aire": round(int(out_u64[6]) / 100.0, 2),
            "rate_nmtec": round(int(out_u64[7]) / 100.0, 2),
            "neg0_ge_rate": int(out_u64[8]),
            "neg0_ge_ge2": int(out_u64[9]),
            "above_bg": bool(out_u64[10]),
            "epi_bit": bool(out_u64[11]),
            "call_code": int(call_code),
            "call": SOURCE_CODE_TO_STR[int(call_code)],
        }

    def cmd5_confounder_audit(
        self,
        is_solid_tissue: bool,
        used_foxp3_tsdr: bool,
        lymph_density_bp: int,
        has_bcell_core: bool,
        on_exogenous_insulin: bool,
        iaa_pos: bool,
        non_insulin_ab_count: int,
    ) -> Dict[str, object]:
        """Executes CMD 5 (`ibe-confounder-audit`) on the 3 LatchBio Substack failure modes."""
        out_u64 = np.zeros(3, dtype=np.uint64)
        packed = self._invoke([
            5,
            1 if is_solid_tissue else 0,
            1 if used_foxp3_tsdr else 0,
            int(lymph_density_bp),
            1 if has_bcell_core else 0,
            1 if on_exogenous_insulin else 0,
            1 if iaa_pos else 0,
            int(non_insulin_ab_count),
            int(out_u64.ctypes.data),
        ])
        return {
            "packed": packed,
            "sjogren_treg_warranted": bool(out_u64[0]),
            "ra_lesion_call": RA_TLS_CODE_TO_STR[int(out_u64[1])],
            "cpi_diabetes_autoimmune_confirmed": bool(out_u64[2]),
        }
