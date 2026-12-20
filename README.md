# ⚡ Lishu-OrnithoCore v2.2 · Causal Unsteady Aerodynamics, A-Stable Implicit FSI & Ornithopter Digital Wind Tunnel

[![License](https://img.shields.io/badge/License-AGPL_3.0_%2F_Commercial-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v2.2.0-10b981.svg)](pyproject.toml)
[![Pro Enterprise Demo](https://img.shields.io/badge/OrnithoCore_Pro_Demo-16K_GPU_%26_Inverse_CAD-00C896.svg)](https://github.lishudijun.com/demo/#flapsim)
[![Portal](https://img.shields.io/badge/Lishu_Portal-github.lishudijun.com-111111.svg)](https://github.lishudijun.com/)

**Lishu-OrnithoCore v2.2** *(formerly `Lishu-FlapSim`, renamed to avoid namespace overlap with Mingshan He's 2026 MuJoCo FlapSim project)* is a strictly causal, real-time unsteady aerodynamics, unconditionally A-stable implicit aeroelastic FSI, and Curle compact-dipole aeroacoustics engine for bio-inspired ornithopters — verified across **430 real wind-tunnel dynamic stall runs** (**350 strictly frozen blind held-out runs across 4 unseen airfoil families**) and **71 real built ornithopters (0.8 g – 1,000 g)**.

> **中文简介**：面向高校科研课题组、仿生扑翼无人机研发团队与飞控研究者的非定常气动与设计审计引擎。本仓库为严格物理隔离的 **Community v2.2 开源版（AGPL-3.0 / 商业双许可，纯 NumPy 零重依赖，`python -O` 零裸 `assert` 安全）**，开放 2D 因果动态失速核、**闭式 1 步隐式后向欧拉（无条件 A-稳定）2D 因果气弹扭转（FSI）**、带马赫数与声学紧致度域校验的 500 Hz Curle 偶极子载荷声学与宽频底噪审计、纯几何功率审计与 350 组未见翼型盲测复现脚本（详见 [中文文档 README_zh.md](README_zh.md)）；**v2.2 Pro 闭源商业版**（RTX 3060 Linux `@triton.jit` 6 叶素 16,384 架并行 `2.36 ms` / `2,079.1M` 机步/s 与 `1.2e-07` 浮点对齐、**静风配平 + 满周期零均值阵风双通道可微逆向 CAD 设计**——`250g Scout -24.0% W / -6.66 dB`、`450g Hover -27.8% W / -6.85 dB / -90.0%` 脉动、**`1.63 KB` 零泄漏混合微残差核把厚翼 `S809` 盲测从 `0.3416` 推至 `0.7417`**、500 Hz 3D MuJoCo 尾流引擎、白盒断翼自救飞控与 **自包含 `ChaCha20-Poly1305 + CTX (CMT-4)` 认证信封及抗合谋客户水印**）严格解耦，仅通过商业授权交付。

---

## What Changed in v2.2 (Red-Team Hardening Release)

1. **Unconditionally A-Stable 1-Step Implicit Backward Euler FSI (`ornithocore/fsi_2d.py` & Pro `aero_fsi_v2.py`)**: Replaces explicit symplectic Euler (which could diverge when $\omega_n \Delta t > 2$ on stiff short carbon spars such as `span = 0.45 m, GJ = 5.0`) with closed-form implicit Euler (`max_twist = 0.149°`, zero divergence for any `GJ > 0`).
2. **Honest Acoustic Domain Guards (`ornithocore/acoustics_2d.py` & Pro `acoustics_v2.py`)**: Emits mandatory `scope_label = "PURE_AERO_LOWER_BOUND"`, `tip_mach`, `compactness_ratio` ($L/\lambda$), non-empty `excluded_sources`, and automatic `NUMERICALLY_UNRESOLVED` degradation when `tip_mach > 0.3` or `compactness_ratio > 0.2`.
3. **Zero-Updraft-Hacking Inverse CAD & Unified 28-Airframe Power Law (Pro v2.2)**: Fixes a v2.1 truncated gust-window flaw (`0.18 s < 0.588 s` period) by enforcing decoupled **calm-air static trim (`gust = 0`)** plus an exact full-cycle zero-mean gust (`T_eval = T_ext = 0.500 s`, discrete mean `0.000000`), aligning Pro electrical power with the 28-airframe empirical scaling law and benchmarking strictly against fair calm-trimmed conventional baselines.
4. **Self-Contained `ChaCha20-Poly1305 + CTX` DRM & Zero Bare `assert`s**: Removes all hardcoded paths and legacy static XOR masking in Pro DRM (`scrypt + HKDF-SHA256 + ChaCha20-Poly1305 + CTX`, fail-closed on any 1-byte tamper); eliminates all bare `assert` statements so test suites enforce invariants under `python -O`.

---

## Community v2.2 (AGPL-3.0) vs Pro / Enterprise v2.2 (Closed-Source Commercial)

| Capability | Community v2.2 (This Repo · AGPL-3.0) | Pro / Enterprise v2.2 (Closed-Source Commercial) |
| :--- | :---: | :---: |
| **Causal 2D Goman-Khrabrov Dynamic Stall Kernel** (`~2.2 μs/step`) | Included | Included (Cython / C99 accelerated) |
| **A-Stable Implicit 2D Causal Aeroelastic FSI (`GJ` Sweep & Flutter)** | Included (`ornithocore fsi-sweep`) | **Coupled 6-Strip & 3D MuJoCo FSI** |
| **500 Hz Curle Loading Aeroacoustics + Broadband Floor + Mach/Scope Guard** | Included (`ornithocore acoustics-demo`) | Integrated into 6-Strip & Inverse Optimizer |
| **Pure-Geometry Lift, Power & Resonant Spring Auditor** (`0.5 g – 2 kg`) | Included (`ornithocore audit-airframe`) | Included + Automated Pareto Sweep |
| **`1.63 KB` Zero-Leakage Causal Micro-Residual Hybrid Core** (`NREL S809` blind `0.3416 → 0.7417`) | Benchmark reported | **Pro / Enterprise** |
| **RTX 3060 `16,384`-Airframe × `6`-Strip Parallel 500 Hz Kernel** (Linux `@triton.jit` `2.36 ms`, `2,079.1M` steps/s, `1.2e-07` parity) | Benchmark reported | **Pro / Enterprise** |
| **Decoupled Calm-Trim + Full-Cycle Gust Differentiable Inverse CAD** (`250g Scout -24.0% W`, `450g Hover -27.8% W / -90.0% ripple`) | Benchmark reported | **Pro / Enterprise** |
| **3D 500 Hz Multi-Strip MuJoCo Engine + 500 Hz Fault-Tolerant Controller** (`14 ms` 3-wing recovery, `4.5 m/s` blind gust) | — | **Pro / Enterprise** |
| **Original Digital Twins (`Lishu-Dragonfly`, `Lishu-Swift`, `Lishu-Manta`) + `ChaCha20-Poly1305+CTX` Forensic DRM** | Specs only | **Pro / Enterprise** |
| **STM32H7 / PX4 Pure-C99 Firmware Export (`< 32 KB`) & HITL Bench Kit** | — | **Enterprise / Custom Contract** |

---

## Verified Benchmark Results (Strict Zero-Leakage Blind Protocol)

### 1. Real Wind-Tunnel Dynamic Stall (Zenodo `1135424` — 80 Calibration + 350 Completely Unseen Blind Runs)

*Community v2.2 runs the pure white-box GK kernel (`~2.20 μs/step`). Pro adds a strictly causal `833`-parameter (`1.63 KB` FP16) bounded micro-residual trained **strictly on the 80 calibration runs only** (zero peeking at the 4 blind airfoils).*

| Airfoil Family | Split | Runs | Quasi-Steady BEM ($R^2$) | Community v2.2 White-Box GK ($R^2$) | **Pro Hybrid (`+1.63 KB`, $R^2$)** | Pro Gain vs White-Box |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Glasgow NACA 0015 | In-sample calibration | 40 | +0.971 | +0.9825 | **+0.9919** | +0.0094 |
| NREL NACA 4415 *(deep stall)* | In-sample calibration | 40 | -1.5915 | +0.5780 | **+0.8611** | **+0.2831** |
| **Glasgow NACA 0030** *(30% thick)* | **Blind held-out (unseen)** | **218** | +0.2053 | +0.5891 | **+0.6985** | **+0.1094** |
| **CENER NACA 64418** *(cambered)* | **Blind held-out (unseen)** | **22** | -0.4541 | +0.7341 | **+0.8028** | **+0.0687** |
| **NREL LS(1)-0417MOD** *(GA(W)-1)* | **Blind held-out (unseen)** | **60** | -2.3302 | +0.5668 | **+0.5896** | +0.0228 |
| **NREL S809** *(21% thick laminar)* | **Blind held-out (unseen)** | **50** | -0.1216 | +0.3416 | **+0.7417** | **+0.4001** *(RMSE -45.5%)* |

### 2. Global Built Ornithopter Audit (Zenodo `25057327`, 0.8 g – 1,000 g, Pure Geometry Only)

- **Lift vs Weight** (`n = 71`): $\log_{10} R^2 = \mathbf{0.7414}$
- **Total Electrical Power** (`n = 28`, zero platform-name peeking): $\log_{10} R^2 = \mathbf{0.8791}$, **89.3% (25/28) within 2×** (`0–50 g`: `91.7%` | `50–250 g`: `100.0%` | `250–1,500 g`: `83.3%`).

### 3. Pro v2.2 Honest RTX 3060 12 GB Verification (Linux/WSL2 + Triton 3.8.0, Closed-Source Pro Benchmark Summary)

*Note: All Pro v2.2 modules (`flapsim_v2`) are physically decoupled from this open-source repository and delivered strictly under commercial licensing.*

- **A-Stable 1-Step Implicit FSI**: Stiff short-spar stress test (`span = 0.45 m, GJ = 5.0`) stays strictly bounded (`max_twist = 0.149°`, zero divergence); soft spar (`GJ = 0.015`) triggers flutter cleanly.
- **Parallel 6-Strip (`3-Point Gauss-Legendre × Tandem`) 500 Hz Simulation**: On RTX 3060 12 GB (`16,384 × 300` steps, exact full-cycle `T_eval = 0.500 s`, `gust_mean = 0.0`), the native Linux `@triton.jit` register-resident kernel runs in **`2.36 ms`** (**`2,079.10M` airframe-steps/s**, `276×` faster than the `652.09 ms` cross-platform vectorized PyTorch CUDA fallback) with **`1.2e-07`** power / **`2.8e-07`** lift parity vs the differentiable mirror, filtering **`3,717 / 16,384`** designs that pass both calm-air trim and full-cycle gust without flutter (`best_calm_P = 24.33 W`).
- **Differentiable Inverse CAD Design (Trimmed-Manifold Warm Start, Decoupled Calm-Air Trim + Full-Cycle Zero-Mean Gust, Unified 28-Airframe Power Law)**:
  - *`250g Quiet Scout` (`7.5 m/s` cruise + `2.5 m/s` full-cycle zero-mean gust)*: vs fair calm-trimmed conventional baseline (`28.46 W`, `L_calm = 2.483 N`), achieves **`21.64 W` (`-24.0%`)**, strictly trimmed in calm air at **`L_calm = 2.431 N` (`-0.89%` vs `W = 2.453 N`)**, `Fx_calm = +0.019 N`, linear loading OASPL `58.71 → 52.05 dB` (**`-6.66 dB`**), lift ripple `1.797 → 0.338 N` (**`-81.2%`**), and `max_twist = 2.17°` under full-cycle gust.
  - *`450g Hover Dragonfly` (`0.0 m/s` horizontal-stroke hover + `2.0 m/s` full-cycle zero-mean gust)*: vs fair calm-trimmed conventional baseline (`49.30 W`, `L_calm = 4.334 N`), the stealth branch (`noise_weight = 0.40`) achieves strict calm-air hover trim **`L_calm = 4.361 N` (`-1.21%` vs `W = 4.415 N`)** at **`35.57 W` (`-27.8%`)**, OASPL **`-6.85 dB`**, and lift ripple **`3.426 → 0.342 N` (`-90.0%`)** via `93.4°` quadrature phase lag (`max_twist = 9.53°` under gust); the endurance branch (`noise_weight = 0.05`) delivers **`35.77 W` (`-27.4%`)** at `L_calm = 4.439 N` (`+0.55%`).
- **500 Hz Curle Compact-Dipole Aeroacoustics (`scope_label = "PURE_AERO_LOWER_BOUND"`)**: **`90°` phase lag** reduces unweighted Curle loading OASPL by **`-5.86 dB`** (`65.19 → 59.33 dB` at 1 m); **`180°` phase lag** cuts vertical lift ripple by **`-70.8%`** (`2.662 → 0.778 N`), with BPM-scaled broadband floor (`~32.0 dBA`), `tip_mach = 0.035` compactness self-check, and explicit exclusion of brushless motor whine, gearbox mesh tones (1–8 kHz), and membrane flutter slap.
- **Self-Contained `OrnithoVaultKey` (`ChaCha20-Poly1305 + CTX`) & Anti-Collusion Watermark**: Authenticated lock (`auth_cos = 1.000000`), fail-closed rejection on wrong passphrase or any 1-byte header/ciphertext/tag tamper (`9/9` live attacks blocked); survives 2-client averaged collusion + noise (`z = 25.44 / 25.16` vs max innocent `2.22`, `0` false positives).

---

## Honest Scope & Limitations

- **Empirically verified against external measurements**: 2D causal dynamic stall + 1.63 KB micro-residual (430 wind-tunnel runs, 350 unseen blind) and pure-geometry ornithopter lift/power scaling (71/28 built craft).
- **Reduced-order screening models (not replacements for wind-tunnel / flight-test sign-off)**: The 6-strip FSI model, tandem wake-capture scaling, and Curle loading + broadband aeroacoustics model are fast physics-based approximations for early design-space screening and control prototyping; real vehicle acoustics and high-order aeroelastic modes require dedicated acoustic-chamber and flight verification.

---

## Quick Start (Pure NumPy + Pandas — Installs in 2 Seconds)

```bash
git clone https://github.com/Lishu-Technologies/Lishu-OrnithoCore.git
cd Lishu-OrnithoCore
pip install -e .

# 1. Run zero-assert test suite under python -O
python -O -m pytest -v tests/

# 2. List reference airframe templates & audit any ornithopter design
ornithocore zoo
ornithocore audit-airframe --mass 250 --span 652 --hz 6.2 --speed 7.5 --resonant

# 3. Run A-stable 2D causal aeroelastic spar-GJ sweep & Curle acoustics demo
ornithocore fsi-sweep --span 0.80 --chord 0.13 --hz 8.0 --speed 6.5
ornithocore acoustics-demo --hz 10.0

# 4. Fetch open Zenodo datasets & reproduce all 430 WT + 71 airframe benchmarks
ornithocore fetch-data
ornithocore validate
```

---

## License, Attribution & Commercial Licensing

- **Software License**: Dual-licensed under **GNU AGPL-3.0** (free for academic & open-source use) and **Commercial License** (for closed-source products & Pro/Enterprise editions). See [LICENSE](LICENSE).
- **External Datasets**: External Zenodo datasets (`CC-BY-4.0`, `CC-BY-SA-4.0`, `CC0-1.0`) are fetched on demand by the user and never bundled. See [NOTICE](NOTICE).
- **Commercial Pro / Enterprise Licensing & Custom Engineering**:
  - **Email**: [founder@lishudijun.com](mailto:founder@lishudijun.com)
  - **WeChat**: `MG31t96`
  - **Related Core Tech**: [Lishu-Technologies/WarpBit](https://github.com/Lishu-Technologies/WarpBit) · [Lishu-Technologies/WarpVec](https://github.com/Lishu-Technologies/WarpVec)
