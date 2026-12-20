"""Automated zero-assert pytest verification suite for Lishu-OrnithoCore Community v2.2 (python -O safe)."""

from __future__ import annotations

import ast
from pathlib import Path
import numpy as np

from ornithocore import (
    AIRFRAME_ZOO,
    EXCLUDED_ACOUSTIC_SOURCES,
    AeroelasticWingSpec2D,
    BidirectionalFSIWing2D,
    compute_curle_acoustics_2d,
    demo_tandem_phase_acoustics,
    demo_tandem_phase_stealth,
    eval_airfoil_dynamic_stall_v15,
    iec_a_weighting_db,
    list_airframes,
    predict_ornithopter_power_and_lift_v15,
    sweep_spar_gj_2d,
)


def demand(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"[ORNITHOCORE TEST FAIL] {msg}")


def test_airframe_zoo_and_auditor():
    names = list_airframes()
    demand(len(names) >= 3, f"Expected >= 3 airframes, got {len(names)}")
    demand(len(AIRFRAME_ZOO) == len(names), "AIRFRAME_ZOO length mismatch")

    res = predict_ornithopter_power_and_lift_v15(
        mass_g=250.0,
        span_mm=652.0,
        f_hz=6.2,
        speed_mps=7.5,
        is_resonant_spring=True,
    )
    demand(isinstance(res, dict), "Auditor must return dict")
    numeric_vals = [v for v in res.values() if isinstance(v, (int, float))]
    demand(any(v > 0 for v in numeric_vals), "Auditor returned no positive metrics")


def test_causal_dynamic_stall_hysteresis():
    t = np.linspace(0.0, 1.0, 250)
    alpha_deg = 10.0 + 12.0 * np.sin(2.0 * np.pi * 2.0 * t)
    cl = eval_airfoil_dynamic_stall_v15(t, alpha_deg, f_osc_hz=2.0)
    demand(len(cl) == len(t), "Output length mismatch")
    demand(bool(np.all(np.isfinite(cl))), "Non-finite Cl detected")
    demand(float(np.max(np.abs(cl))) > 0.5, "Unrealistic flat Cl response")


def test_bidirectional_fsi_astable_stiff_and_dt_half():
    # OC-4 verification: stiff short spar (omega_n * dt > 2.0) must remain unconditionally A-stable
    stiff_spec = AeroelasticWingSpec2D(span_m=0.45, chord_m=0.12, spar_gj=5.0)
    stiff_wing = BidirectionalFSIWing2D(stiff_spec)
    for step in range(200):
        th, dcl0, fl = stiff_wing.step(f_normal_N=4.0 * np.sin(0.1 * step), v_rel_mps=7.0, dt=0.002)
        demand(np.isfinite(th) and np.isfinite(dcl0), "Stiff FSI produced non-finite state")
        demand(not fl and abs(th) < 0.05, f"Stiff spar diverged or fluttered: th={th}")

    # Sweep + dt vs dt/2 convergence
    s_dt = sweep_spar_gj_2d(span_m=0.80, chord_m=0.13, f_hz=8.0, v_cruise_mps=6.5, dt=0.002)
    s_half = sweep_spar_gj_2d(span_m=0.80, chord_m=0.13, f_hz=8.0, v_cruise_mps=6.5, dt=0.001)
    demand(isinstance(s_dt, list) and len(s_dt) >= 3, "Sweep must return >= 3 rows")
    demand(any(row["flutter_detected"] for row in s_dt), "Soft spar GJ=0.015 must trigger flutter")
    # Check dt/2 convergence on nominal compliant spar GJ=0.10 (index 2)
    rel_l = abs(s_dt[2]["mean_lift_N"] - s_half[2]["mean_lift_N"]) / max(abs(s_half[2]["mean_lift_N"]), 1e-6)
    demand(rel_l < 0.08, f"FSI dt/2 convergence error too large: {rel_l:.4f}")


def test_curle_acoustics_l4_d5_002_honest_scope():
    a_1k = float(iec_a_weighting_db(np.array([1000.0]))[0])
    demand(abs(a_1k) < 0.05, f"IEC A-weighting at 1 kHz wrong: {a_1k}")

    t = np.linspace(0.0, 0.5, 250, endpoint=False)
    fz = 2.5 + 1.2 * np.sin(2.0 * np.pi * 10.0 * t)
    fx = 0.4 * np.cos(2.0 * np.pi * 10.0 * t)
    ac = compute_curle_acoustics_2d(fz, fx, dt=0.002, tip_speed_mps=12.0)
    demand(isinstance(ac, dict), "Acoustics output must be dict")
    demand(ac["loading_oaspl_1m_db"] > 40.0, f"Unexpected OASPL: {ac['loading_oaspl_1m_db']}")
    demand(ac["aero_total_est_1m_dba"] > 20.0, "Broadband floor failed")
    demand(ac["total_aero_dba"] >= ac["loading_dba"] - 1e-9, "Invalid floor aggregation")
    demand(ac["scope_label"] == "PURE_AERO_LOWER_BOUND", f"Wrong scope_label: {ac.get('scope_label')}")
    demand(ac["excluded_sources"] == EXCLUDED_ACOUSTIC_SOURCES, "Missing excluded_sources")
    demand(ac["domain_validity_status"] == "SUPPORTED" and ac["tip_mach"] < 0.3, f"Bad Mach validity: {ac}")

    # High-Mach out-of-scope check (L4-D5-002)
    ac_hi = compute_curle_acoustics_2d(fz, fx, dt=0.002, tip_speed_mps=140.0)
    demand(ac_hi["domain_validity_status"] == "NUMERICALLY_UNRESOLVED", "High-Mach must be NUMERICALLY_UNRESOLVED")

    demo = demo_tandem_phase_acoustics(f_hz=10.0)
    demand(demo == demo_tandem_phase_stealth(f_hz=10.0), "Alias parity broken")
    demand(demo["loading_oaspl_reduction_90_vs_0_db"] > 4.0, "90-deg loading reduction too small")
    demand(demo["ripple_reduction_180_vs_0_pct"] > 60.0, "180-deg ripple reduction too small")


def test_zero_bare_asserts_across_community_repo():
    root = Path(__file__).resolve().parents[1]
    bad: list[str] = []
    for pyf in sorted(root.rglob("*.py")):
        tree = ast.parse(pyf.read_text(encoding="utf-8"), filename=str(pyf))
        lines = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        if lines:
            bad.append(f"{pyf.relative_to(root)}:{lines}")
    demand(not bad, f"Bare assert statements found (unsafe under python -O): {bad}")
