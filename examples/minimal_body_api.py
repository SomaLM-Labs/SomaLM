"""
Minimal 15-Line Local Body API Quickstart for SomaLM (`SomaStudio`)
Zero third-party dependencies (uses Python standard library only).

Prerequisites:
  1. Launch `SomaStudio.exe` from the Portable Windows Trial release.
  2. Run: `python examples/minimal_body_api.py`
"""
import json
import time
import urllib.request

BODY_URL = "http://127.0.0.1:7861"


def get_status() -> dict:
    with urllib.request.urlopen(f"{BODY_URL}/api/body/status", timeout=3.0) as r:
        return json.loads(r.read().decode("utf-8"))


def act(payload: dict) -> dict:
    req = urllib.request.Request(
        f"{BODY_URL}/api/body/act",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=3.0) as r:
        return json.loads(r.read().decode("utf-8"))


if __name__ == "__main__":
    st = get_status()
    print(f"[SomaLM Online] Brain={st['active_brain']} | BPM={st['heart_rate_bpm']} | FootLoad={st['foot_load_lr']}")

    print("1) Inspecting both hands in 1st-person EYE CAM...")
    act({"action": "look_hands", "text": "Ten articulated fingers under real gravity. Not a single keyframe."})
    time.sleep(3.5)

    print("2) Striding forward across the physics floor...")
    act({"action": "walk_forward", "text": "Walking live on pure consumer CPU.", "duration_s": 3.5})
    time.sleep(2.0)

    print("3) Applying a 105N lateral physical shove mid-stride!")
    shove_evt = act({"shove_n": [85.0, -62.0]})
    print("   Shove impact:", shove_evt)
    time.sleep(1.2)

    st_after = get_status()
    print(f"   Post-shove autonomic pulse: {st_after['heart_rate_bpm']} BPM | FootLoad={st_after['foot_load_lr']}")
