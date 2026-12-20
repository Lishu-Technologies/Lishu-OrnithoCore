# ⚡ Lishu-OrnithoCore v2.2 · 因果非定常气动、无条件 A-稳定气弹与仿生扑翼数字风洞

[![License](https://img.shields.io/badge/License-AGPL_3.0_%2F_Commercial-blue.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v2.2.0-10b981.svg)](pyproject.toml)
[![Pro Enterprise Demo](https://img.shields.io/badge/OrnithoCore_Pro_Demo-16K_GPU_%26_Inverse_CAD-00C896.svg)](https://github.lishudijun.com/demo/#flapsim)
[![Portal](https://img.shields.io/badge/Lishu_Portal-github.lishudijun.com-111111.svg)](https://github.lishudijun.com/)

> **架构解耦声明**：本仓库为**物理隔离的 Community v2.2 开源版**（GNU AGPL-3.0 / 商业双许可，仅依赖 NumPy + Pandas，2 秒安装，`python -O` 零裸 `assert` 安全），**不包含任何闭源商业版代码**。商业闭源 **Pro / Enterprise v2.2 SDK**（Linux `@triton.jit` 16,384 架 6 叶素 GPU 并行核、静风配平+满周期阵风双通道可微逆向 CAD、`1.63 KB` 混合微残差、500 Hz 3D MuJoCo 闭环与断翼自救飞控、`ChaCha20-Poly1305 + CTX` 商业 DRM）与开源版严格解耦，仅通过商业授权交付。

**Lishu-OrnithoCore v2.2** 是一套面向仿生扑翼飞行器（Ornithopter）的严格因果、实时非定常气动、无条件 A-稳定隐式气弹耦合（FSI）与 Curle 紧致偶极子气动声学引擎，已在 **430 组真实风洞动态失速实验**（含 **4 类未见翼型共 350 组严格冻结盲测**）及 **71 架全球实测扑翼机（0.8 g – 1,000 g）** 上完成定量验证。

---

## v2.2 核心升级亮点（红队加固版）

1. **无条件 A-稳定 1 步隐式后向欧拉气弹核（`ornithocore/fsi_2d.py`）**：彻底取代传统显式辛欧拉积分（当高刚度碳纤短梁 $\omega_n \Delta t > 2$ 时易发散），对 `span = 0.45 m, GJ = 5.0` 极端短梁实测最大扭转 **`0.149°`** 零发散，对任意 `GJ > 0` 保持无条件稳定。
2. **诚实作用域 Curle 气动声学（`ornithocore/acoustics_2d.py`）**：强制输出 `scope_label = "PURE_AERO_LOWER_BOUND"`、翼尖马赫数 `tip_mach`、声学紧致度 `compactness_ratio`（$L/\lambda$）与明确排除源清单（无刷电机电磁啸叫、齿轮箱 1–8 kHz 啮合音、翼膜颤振拍击），超域自动降级标记 `NUMERICALLY_UNRESOLVED`。
3. **零裸 `assert` 与零外部数据捆绑**：全仓消除裸 `assert`（`python -O` 下测试门禁 100% 生效），外部 Zenodo 公开数据集仅由用户通过 `ornithocore fetch-data` 按需拉取，不随源码分发。

---

## 开源版（Community v2.2）vs 商业闭源版（Pro / Enterprise v2.2）严格解耦对照

| 核心能力 | Community v2.2（本开源仓库 · AGPL-3.0） | Pro / Enterprise v2.2（闭源商业授权） |
| :--- | :---: | :---: |
| **2D 严格因果 Goman-Khrabrov 动态失速核**（`~2.2 μs/步`） | ✅ 开源内置 | ✅ Cython / C99 加速 |
| **2D 无条件 A-稳定隐式气弹扭转 FSI（`GJ` 扫描与颤振边界）** | ✅ `ornithocore fsi-sweep` | ✅ **6 叶素耦合 + 3D MuJoCo FSI** |
| **500 Hz Curle 载荷声学 + BPM 宽频底噪 + 域校验守卫** | ✅ `ornithocore acoustics-demo` | ✅ 集成进 6 叶素与可微逆向目标 |
| **纯几何升力、电功耗与谐振弹簧设计审计器**（`0.5 g – 2 kg`） | ✅ `ornithocore audit-airframe` | ✅ 全自动帕累托扫描 |
| **`1.63 KB` 零泄漏因果微残差混合核**（厚翼 `S809` 盲测 `0.3416 → 0.7417`） | 公开基准数据 | 🔒 **Pro / Enterprise 商业版** |
| **RTX 3060 `16,384` 架 × `6` 叶素 500 Hz 并行核**（Linux `@triton.jit` `2.36 ms` / `2,079.1M` 机步/s，`1.2e-07` 对齐） | 公开基准数据 | 🔒 **Pro / Enterprise 商业版** |
| **静风配平 + 满周期零均值阵风双通道可微逆向 CAD**（`250g Scout -24.0% W`、`450g Hover -27.8% W / -90.0%` 脉动） | 公开基准数据 | 🔒 **Pro / Enterprise 商业版** |
| **3D 500 Hz 多叶素 MuJoCo 尾流闭环 + 断翼自救飞控**（`14 ms` 三翼自救、`4.5 m/s` 盲阵风） | — | 🔒 **Pro / Enterprise 商业版** |
| **原创数字孪生机架 + 自包含 `ChaCha20-Poly1305+CTX` 防篡改与抗合谋水印 DRM** | 仅公开规格 | 🔒 **Pro / Enterprise 商业版** |
| **STM32H7 / PX4 纯 C99 固件导出（`< 32 KB`）与 HITL 半实物台架** | — | 🔒 **Enterprise 定制交付** |

---

## 实测验收基准（零泄漏盲测协议）

### 1. 真实风洞动态失速实验（Zenodo `1135424`：80 组校准 + 350 组完全未见翼型盲测）

| 翼型族 | 数据集划分 | 跑次 | 准定常 BEM ($R^2$) | Community v2.2 纯白盒 GK ($R^2$) | **Pro 商业混合核 (`+1.63 KB`, $R^2$)** | Pro 净增益 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Glasgow NACA 0015 | 校准集 | 40 | +0.971 | +0.9825 | **+0.9919** | +0.0094 |
| NREL NACA 4415（深失速） | 校准集 | 40 | -1.5915 | +0.5780 | **+0.8611** | **+0.2831** |
| **Glasgow NACA 0030**（30% 厚翼） | **未见翼型盲测** | **218** | +0.2053 | +0.5891 | **+0.6985** | **+0.1094** |
| **CENER NACA 64418**（弯度翼） | **未见翼型盲测** | **22** | -0.4541 | +0.7341 | **+0.8028** | **+0.0687** |
| **NREL LS(1)-0417MOD** | **未见翼型盲测** | **60** | -2.3302 | +0.5668 | **+0.5896** | +0.0228 |
| **NREL S809**（21% 厚层流翼） | **未见翼型盲测** | **50** | -0.1216 | +0.3416 | **+0.7417** | **+0.4001** *(RMSE -45.5%)* |

### 2. 全球实测扑翼机纯几何审计（Zenodo `25057327`，0.8 g – 1,000 g）

- **升力 vs 重力**（`n = 71`）：$\log_{10} R^2 = \mathbf{0.7414}$
- **总电功耗**（`n = 28`，零机型名窥探）：$\log_{10} R^2 = \mathbf{0.8791}$，**89.3%（25/28）落在 2× 误差带内**。

### 3. Pro v2.2 商业版 RTX 3060 12 GB（Linux/WSL2 + Triton 3.8.0）实测摘要

- **16,384 架 × 300 步 6 叶素 500 Hz 并行核**：Linux `@triton.jit` 实测 **`2.36 ms`**（**`2,079.10M` 机步/s**，较 Windows PyTorch 向量化回退 `652.09 ms` 提速 **276×**），与可微镜像浮点相对误差 **`1.2e-07`**（升力 `2.8e-07`），单次筛选出 `3,717 / 16,384` 同时通过静风配平与满周期阵风无颤振方案。
- **双通道可微逆向 CAD（静风配平流形热启动 + 满周期零均值阵风 `T_eval = T_ext = 0.500 s`）**：
  - `250g Quiet Scout`（`7.5 m/s` 巡航 + `2.5 m/s` 阵风）：相对严格静风配平的常规基线（`28.46 W`），实测降至 **`21.64 W`（`-24.0%`）**、静风升力误差 **`-0.89%`**、载荷 OASPL **`-6.66 dB`**、升力脉动 **`-81.2%`**。
  - `450g Hover Dragonfly`（`0.0 m/s` 水平扑动悬停 + `2.0 m/s` 阵风）：静音低脉动分支（`noise_weight=0.40`）降至 **`35.57 W`（`-27.8%`）**、OASPL **`-6.85 dB`**、脉动 **`-90.0%`**（`93.4°` 正交抵消，静风误差 `-1.21%`）；续航省功分支（`noise_weight=0.05`）实测 **`35.77 W`（`-27.4%`）**（静风误差 `+0.55%`）。
- **500 Hz Curle 声学与 `ChaCha20-Poly1305+CTX` 商业 DRM**：`90°` 相位加载 OASPL **`-5.86 dB`**，`180°` 相位升力脉动 **`-70.8%`**；商业加密包通过 9/9 实时 1 字节篡改 fail-closed 攻防与双客户合谋水印溯源（`z = 25.44 / 25.16` vs 无辜最大 `2.22`）。

---

## 快速上手（纯 NumPy + Pandas，2 秒安装）

```bash
git clone https://gitee.com/ma-chengyu/Lishu-OrnithoCore.git
cd Lishu-OrnithoCore
pip install -e .

# 1. 运行零裸 assert 单元测试（python -O 安全）
python -O -m pytest -v tests/

# 2. 查看内置参考机架并审计任意扑翼设计
ornithocore zoo
ornithocore audit-airframe --mass 250 --span 652 --hz 6.2 --speed 7.5 --resonant

# 3. 运行无条件 A-稳定 2D 气弹刚度扫描与 Curle 气动声学演示
ornithocore fsi-sweep --span 0.80 --chord 0.13 --hz 8.0 --speed 6.5
ornithocore acoustics-demo --hz 10.0

# 4. 按需拉取 Zenodo 公开数据集并复现 430 组风洞 + 71 架真机基准
ornithocore fetch-data
ornithocore validate
```

---

## 许可协议与商业授权

- **软件协议**：采用 **GNU AGPL-3.0**（学术与开源项目免费）与 **商业授权** 双许可模式，详见 [LICENSE](LICENSE)。
- **外部数据集**：外部 Zenodo 实验数据按需由用户自行下载，不随本仓库分发，详见 [NOTICE](NOTICE)。
- **Pro / Enterprise 闭源商业版 SDK、定制气动/飞控联合研发与企业授权**：
  - **邮箱**：[founder@lishudijun.com](mailto:founder@lishudijun.com)
  - **微信**：`MG31t96`
  - **在线演示与矩阵**：[github.lishudijun.com](https://github.lishudijun.com/) · [WarpBit](https://gitee.com/ma-chengyu/WarpBit)
