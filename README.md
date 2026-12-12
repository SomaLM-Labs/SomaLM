# SomaLM — Real-Time Physical Motor Brain & Local Body API (CPU-Only · 60 FPS · Zero Animations)

<p align="center">
  <img src="assets/somlm_hero_demo.gif" alt="SomaLM 60 FPS Live Shove Recovery & Zero-Shot VRM Hot-Swap" width="100%" />
</p>

<p align="center">
  <b>0 Pre-Baked Keyframes · 0 Blend Trees · 0 GPU Required · Any Custom <code>.VRM</code> Avatar · Open Local Body API</b><br/>
  <a href="../../releases/latest"><b>⬇ Download Free Windows x64 Portable Trial (.zip)</b></a> ·
  <a href="#2-connect-local-ollama--sillytavern--your-own-agent"><b>Ollama & SillyTavern Guides</b></a> ·
  <a href="#3-local-body-api-5-lines-of-code"><b>Body API Spec</b></a> ·
  <a href="https://x.com/ygbyny"><b>X (@ygbyny)</b></a>
</p>

---

## Why SomaLM?

Today's 3D characters, AI companions, and VTuber rigs are stuck between two dead ends:
1. **Canned keyframe loops & blend trees** — lifeless idle animations that clip, repeat, and cannot physically react when pushed or interrupted mid-sentence.
2. **Raw physics ragdolls** — drop a 53-bone humanoid + 10 articulated fingers into 9.81 m/s² gravity without a trained motor brain and it collapses onto the floor in 0.3 seconds.

**SomaLM** is a real-time neural motor foundation model trained from scratch to hold balance, walk, turn, gesture with all ten fingers, recover from sudden `100N+` physical shoves mid-sentence, and hot-swap zero-shot onto **any user `.VRM` avatar** — running live at **60 FPS on a standard consumer CPU (`0 GPU`)**.

It exposes a clean **Local Body API (`http://127.0.0.1:7861` + `ws://127.0.0.1:7862`)** so you can give **Ollama**, **SillyTavern**, **Grok**, **Claude**, **OpenAI**, or your own Python/JS agent a real physical body in 5 lines of code.

---

## Key Capabilities

- **Pure Real-Time Motor Control (`60 FPS` on Consumer CPU)** — Every joint torque, heel strike, weight shift, and finger curl is solved live under gravity. Zero `.fbx`/`.bvh` playback clips.
- **Unscripted Physical Shove Recovery & Autonomic Reflex** — Click `Push` (or send a force vector over HTTP) mid-sentence: speech hard-cuts in `<10 ms`, autonomic heart rate spikes (`72 → 126+ BPM · IMPACT`), the body executes a cross-step balance save, and your LLM immediately reacts to the physical shove.
- **1st-Person Binocular `EYE CAM` Vision** — Live head-mounted camera mounted inside the skull lets vision-capable models (`Ollama llava/gemma3`, `Grok`, `GPT-4o`) literally see their own hands, fingers, and posture shifts.
- **Zero-Shot `.VRM` Hot-Swap** — Drag and drop any standard VRoid / anime / humanoid `.vrm` file (with **0 animations** inside the file) straight onto the viewport; the live 53-bone + 10-finger motor stream binds instantaneously with hair/skirt spring dynamics and vowel lip-sync.
- **Zero-Install, Offline-Ready Portable Trial** — No signup wall, no cloud telemetry, no GPU driver headaches. Works out of the box offline (with a built-in Hitchhiker persona), with Local **Ollama**, or BYOK (`xAI Grok`, `OpenAI`, `DeepSeek` — keys encrypted locally via Windows DPAPI).

---

## 1. Quickstart (30 Seconds on Windows x64)

1. Download **`SomaStudio_v0.1.0_Win64_Portable_Trial.zip`** from [**GitHub Releases**](../../releases/latest).
2. Extract anywhere and double-click **`SomaStudio.exe`** (no Python or CUDA installation required).
3. A `1440×900` workbench window opens automatically at `http://127.0.0.1:7861`:
   - Click **`Push`** in the top-right toolbar to hit the body with a live force vector.
   - Click **`Swap VRM`** (or drag any `.vrm` file onto the canvas) to hot-swap bodies mid-stride.
   - Click **`⚙ Brain`** to select **Local Ollama** (`http://127.0.0.1:11434/v1`), **xAI Grok**, **OpenAI**, **DeepSeek**, or the zero-key offline **Built-in Hitchhiker**.

---

## 2. Connect Local Ollama / SillyTavern / Your Own Agent

### Option A: Native Built-in Ollama (Zero Code)
1. Start Ollama locally (`ollama serve` and pull any model, e.g. `ollama pull llama3.2` or `qwen2.5`).
2. Inside `SomaStudio`, open **`⚙ Brain`** → set **Provider** to **`Local Ollama`**, enter your model tag (`llama3.2`), and click **Save & Awaken**.

### Option B: Standalone Python Ollama Agent
Run [`examples/ollama_body_agent.py`](examples/ollama_body_agent.py) to feed live proprioceptive telemetry (`BPM`, bilateral foot ground-reaction loads, spine pitch) into your local Ollama model and drive the body synchronously:

```bash
python examples/ollama_body_agent.py --model llama3.2
```

### Option C: SillyTavern `.VRM` Live Body Bridge
Run [`examples/sillytavern_body_bridge.py`](examples/sillytavern_body_bridge.py) to wrap any OpenAI-compatible backend (`Ollama`, `OpenRouter`, `xAI`, `OpenAI`) and mirror your SillyTavern character's dialogue straight into live 60 FPS `.VRM` body motion:

```bash
python examples/sillytavern_body_bridge.py --upstream http://127.0.0.1:11434/v1 --port 7865
```
Then set SillyTavern's **Chat Completion → Custom OpenAI URL** to `http://127.0.0.1:7865/v1`.

---

## 3. Local Body API (5 Lines of Code)

Once `SomaStudio.exe` is running, any language can read proprioception and trigger motor intents over localhost HTTP (`:7861`) or subscribe to the `60 Hz` 53-bone quaternion stream over WebSocket (`ws://127.0.0.1:7862`).

### Read Live Proprioception (`GET /api/body/status`)
```bash
curl http://127.0.0.1:7861/api/body/status
```
```json
{
  "status": "online",
  "active_brain": "somalm-flash",
  "heart_rate_bpm": 72,
  "dont_panic": false,
  "active_action": "calm_talk",
  "chest_pitch_deg": 1.7,
  "foot_load_lr": [0.51, 0.49],
  "zero_prebaked_animations": true
}
```

### Drive Motor Intent or Apply External Force (`POST /api/body/act`)
```python
import requests

# 1. Trigger a live neural motor intention + spoken subtitle
requests.post("http://127.0.0.1:7861/api/body/act", json={
    "action": "look_hands",  # wave | raise_hand | look_hands | inspect_fingers | walk_forward | turn_left | turn_right | step_left | step_right | bow | catch_balance | calm_talk
    "text": "Ten real fingers under Earth gravity."
})

# 2. Inject an external physical shove vector [Fx, Fy] in Newtons
requests.post("http://127.0.0.1:7861/api/body/act", json={
    "shove_n": [95.0, -45.0]
})
```

See [`examples/minimal_body_api.py`](examples/minimal_body_api.py) for a complete zero-dependency runnable script.

---

## Model Tiers

| Tier | Footprint | Hardware | Availability |
| :--- | :--- | :--- | :--- |
| **SomaLM Flash Nano** | Ultra-Light | Any x64 Laptop CPU (`60 FPS`) | Included in Free Portable Trial |
| **SomaLM Flash** | Standard CPU | Consumer Desktop / Laptop CPU (`60 FPS`) | Included in Free Portable Trial |
| **SomaLM Pro** | Full Flagship | Multi-Core Consumer CPU (`60 FPS`) | Early Access / Studio Partners |
| **SomaLM Ultra** | World & Touch | Terrain + Object Manipulation | In Training |

---

## About & Contact

Built solo by an 18-year-old independent researcher exploring pure-CPU real-time physical motor foundation models for embodied AI and interactive characters.

- **X / Updates:** [@ygbyny](https://x.com/ygbyny)
- **Founder / Partnerships / Pro Early Access:** `hutaoyinyuewoaiya@gmail.com`
- **License:** SDK & integration scripts under [MIT](LICENSE); `SomaStudio` binary engine & encrypted `.somapak` motor weights provided free for personal & developer evaluation.
