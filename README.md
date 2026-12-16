# Soma Studio v0.2.0

[![Preprint DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25264330.svg)](https://doi.org/10.5281/zenodo.25264330)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25176342.svg)](https://doi.org/10.5281/zenodo.25176342)

**Real-Time 480 Hz Pure-CPU Physical Body for Local LLMs (0% GPU / 0 MB VRAM • 100% Free Forever & Air-Gapped Offline)**

> 📄 **Technical Report & Benchmark Dataset (`SomaForce-DB v1.1`, CERN Zenodo):** [https://doi.org/10.5281/zenodo.25176342](https://doi.org/10.5281/zenodo.25176342)

<p align="center">
  <b>0 Pre-Baked Keyframes · 0 Blend Trees · 0 MB GPU VRAM · Any Custom <code>.VRM</code> / <code>.GLB</code> Avatar · Open Local Body API</b><br/>
  <a href="https://github.com/SomaLM-Labs/SomaLM/releases/tag/v0.2.0"><b>Release Page (v0.2.0)</b></a> ·
  <a href="https://github.com/SomaLM-Labs/SomaLM/releases/download/v0.2.0/SomaStudio_v0.2.0_Win64_Community_Offline.zip"><b>⬇ Direct Win64 Portable .zip (236.37 MB, Zero Install)</b></a> ·
  <a href="#local-body-api--examples"><b>Body API Spec</b></a> ·
  <a href="https://x.com/ygbyny"><b>X (@ygbyny)</b></a>
</p>

- **Release Page**: https://github.com/SomaLM-Labs/SomaLM/releases/tag/v0.2.0
- **Direct Win64 Portable `.zip` (`236.37 MB`, Zero Install)**: https://github.com/SomaLM-Labs/SomaLM/releases/download/v0.2.0/SomaStudio_v0.2.0_Win64_Community_Offline.zip
- **SHA-256**: `c449f3b85b58ffe760426d7378491269eb36dbd1e4471b9be705ddbfcd07ae4c`

https://github.com/user-attachments/assets/87384429-4d27-4849-905c-5a97bd30460d

---

## Why Soma Studio? (`0 MB VRAM` for `r/LocalLLM` & `.VRM` Creators)

Your GPU VRAM belongs 100% to your local `14B / 32B / 70B` LLM. Soma runs its entire real-time 67-DOF rigid-body gravity, foot-ground contact, and reflex loop on **pure CPU (`~8.9 ms/tick` at locked 60 FPS, `0.0 N` invisible root-assist forces, zero canned keyframe loops)**.

---

## What's New in v0.2.0

- **100% Air-Gapped Offline Out-of-the-Box**: Unplug Wi-Fi, double-click `SomaStudio.exe`, and interact immediately (no cloud lock, no trial, zero telemetry).
- **Mid-Sentence Interrupt & Continuous Locomotion**: Interrupt speech on the fly for smooth S-curve walking, braking, and waving under real gravity.
- **Live 3D Physical Ball Tracking & Swatting**: Toss 3D physical orbs from multiple angles and watch mid-air tracking & swatting.
- **Instant In-Place `.VRM` / `.GLB` Hot-Swap + CPU Voice Morph + 45° Bow**: Drag & drop any `.VRM` / `.GLB` avatar onto the window mid-run (includes commercial-cleared original chassis + CC0 open-source `Vita.vrm`).
- **Native Local Ollama & Localhost Bridge**: Connect straight to `http://127.0.0.1:11434/v1` (Ollama / llama.cpp), OpenAI-compatible APIs, or xAI Grok, or control the body directly via `http://127.0.0.1:7861` REST/WebSocket endpoints.

---

## Quick Start (Win64 Portable)

1. Download & extract `SomaStudio_v0.2.0_Win64_Community_Offline.zip`.
2. Double-click `SomaStudio.exe` (works immediately offline).
3. *(Optional)* Open **Settings** to point to local Ollama (`http://127.0.0.1:11434/v1`) or drag & drop any `.vrm` / `.glb` file onto the viewport.

---

## Local Body API & Examples

Once `SomaStudio.exe` is running, any language can read proprioception and drive motor intents over localhost HTTP (`:7861`) or subscribe to the 60 Hz quaternion stream over WebSocket (`ws://127.0.0.1:7862`):

- **Read Live Proprioception**: `GET http://127.0.0.1:7861/api/body/status`
- **Drive Motor Intent or Physical Force**: `POST http://127.0.0.1:7861/api/body/act`
- **Python & SillyTavern Integration Scripts**:
  - `examples/minimal_body_api.py` — minimal zero-dependency HTTP control script
  - `examples/ollama_body_agent.py` — local Ollama proprioceptive agent (`python examples/ollama_body_agent.py --model llama3.2`)
  - `examples/sillytavern_body_bridge.py` — OpenAI-compatible proxy for SillyTavern (`python examples/sillytavern_body_bridge.py --upstream http://127.0.0.1:11434/v1 --port 7865`)

---

## 📄 Technical Report & Biomechanical Benchmark (`SomaForce-DB`)

[![DOI](https://img.shields.io/badge/CERN_Zenodo_DOI-10.5281%2Fzenodo.25176342-007ec6?logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25176342)

- **Technical Report & Open Academic Benchmark (`SomaForce-Mini v1.0`, `CC-BY-NC-4.0`)**: [**10.5281/zenodo.25176342**](https://doi.org/10.5281/zenodo.25176342) *(CERN Zenodo Permanent Archive)*
- **Verified `480 Hz` Zero-Wrench Closed-Loop Findings**:
  - **`14.7×` Idle Metabolic Savings & `62.2×` Lower Contact Jerk** via emergent adaptive antagonist co-activation (`32.59 W_eq` quiet stance vs. `479.96 W_eq` frozen-rigid baseline) without any human EMG supervision.
  - **`100%` (`8/8` Azimuths) `115 N` Thorax Impulse Survival** (`433.3 ms` mean balance recovery; strict `0.0000 N` pelvis root assist), whereas frozen-rigid and frozen-passive baselines suffer `0/8` topple/buckling (*The Compliance–Stiffness Paradox*).
  - **`8.39 ms/frame` (`119.2 FPS` equiv.) Pure-CPU Runtime** with **`0% GPU / 0 MB VRAM`**.

### Citation (BibTeX)

```bibtex
@techreport{gao2026somaforcedb,
  author      = {Gao, Zichen},
  title       = {{SomaForce-DB}: Emergent Antagonist Stiffness and Joint Torque Dynamics in Zero-Wrench 480 {Hz} Humanoid Control without {EMG} Supervision},
  institution = {Soma Labs},
  address     = {Macau SAR, China},
  year        = {2026},
  month       = dec,
  version     = {v1.1},
  doi         = {10.5281/zenodo.25176342},
  url         = {https://doi.org/10.5281/zenodo.25176342}
}
```

---

## Academic Publications & Citation

- **Theoretical Preprint (Dec 2026):** Zichen Gao, *"Gauge-Invariant Latent Subspace Expansion and Disjoint-Submanifold Velocity-Field Consolidation for Zero-Wrench Continuous Physical Control"*, Soma Labs & Macau University of Science and Technology (MUST). Official CERN Zenodo DOI: [`10.5281/zenodo.25264330`](https://doi.org/10.5281/zenodo.25264330)
- **Biomechanical Benchmark Dataset (Dec 2026):** Zichen Gao, *"SomaForce-DB v1.1: Subcutaneous Multi-Contact Neuromuscular Dark-Matter Dynamics Under Zero-Wrench Control"*, Soma Labs. Official CERN Zenodo DOI: [`10.5281/zenodo.25176342`](https://doi.org/10.5281/zenodo.25176342)

```bibtex
@misc{gao2026gauge,
  author       = {Gao, Zichen},
  title        = {{Gauge-Invariant Latent Subspace Expansion and Disjoint-Submanifold Velocity-Field Consolidation for Zero-Wrench Continuous Physical Control}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0},
  doi          = {10.5281/zenodo.25264330},
  url          = {https://doi.org/10.5281/zenodo.25264330}
}

@dataset{gao2026somaforce,
  author       = {Gao, Zichen},
  title        = {{SomaForce-DB: Subcutaneous Multi-Contact Neuromuscular Dark-Matter Dynamics Under Zero-Wrench Control}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.1},
  doi          = {10.5281/zenodo.25176342},
  url          = {https://doi.org/10.5281/zenodo.25176342}
}
```

---

## About & Contact

Built solo by an independent researcher exploring pure-CPU real-time physical motor bodies for local LLMs and interactive characters.

- **X / Updates**: [@ygbyny](https://x.com/ygbyny)
- **Contact / Partnerships**: hutaoyinyuewoaiya@gmail.com
- **License**: SDK & integration scripts under MIT; SomaStudio binary engine & motor weights provided free forever for offline personal & developer use.
