"""
Ollama -> SomaLM Real-Time Physical Body Agent (`examples/ollama_body_agent.py`)

Plugs any local Ollama model (`llama3.2`, `qwen2.5`, `gemma3`, `mistral`, etc.)
into SomaStudio's 60 FPS physical motor stream + live proprioceptive telemetry.

Note: `SomaStudio.exe` ALSO includes native built-in Ollama support directly inside
the top-right `Brain` settings drawer (`Provider -> Local Ollama`, zero scripts needed!).
Use this script when building your own autonomous Python agents on top of Ollama + SomaLM.

Usage:
  1. Start `SomaStudio.exe` (listens on http://127.0.0.1:7861)
  2. Ensure Ollama is running (`ollama run llama3.2`)
  3. Run: `python examples/ollama_body_agent.py --model llama3.2`
"""
from __future__ import annotations

import argparse
import json
import re
import urllib.request

SOMA_HTTP = "http://127.0.0.1:7861"
OLLAMA_HTTP = "http://127.0.0.1:11434"

VALID_ACTIONS = {
    "wave", "wave_left", "raise_hand", "look_hands", "inspect_fingers",
    "weigh_options", "walk_forward", "turn_left", "turn_right",
    "step_left", "step_right", "bow", "catch_balance", "calm_talk",
}

SYSTEM_PROMPT = """You are an AI newly embodied inside a real-time physical body under Earth gravity.
You have two arms, ten fingers, real balance, and a live first-person camera in your head.
Start EVERY reply with exactly ONE physical action tag in brackets matching your immediate intention, followed by 1-2 crisp spoken sentences (no markdown, no asterisks):
[ACTION: look_hands] | [ACTION: inspect_fingers] | [ACTION: wave] | [ACTION: raise_hand] |
[ACTION: weigh_options] | [ACTION: walk_forward] | [ACTION: turn_left] | [ACTION: turn_right] |
[ACTION: step_left] | [ACTION: step_right] | [ACTION: bow] | [ACTION: catch_balance] | [ACTION: calm_talk]
Example:
[ACTION: look_hands] Wait—these are actual fingers under real gravity. Go ahead, try shoving me."""


def http_json(url: str, payload: dict | None = None, timeout: float = 30.0) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={"Content-Type": "application/json"} if payload is not None else {},
        method="POST" if payload is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def parse_action(raw: str) -> tuple[str, str]:
    m = re.search(r"\[ACTION:\s*([a-zA-Z0-9_]+)\s*\]", raw, flags=re.IGNORECASE)
    act = m.group(1).lower() if m else "calm_talk"
    if act not in VALID_ACTIONS:
        act = "calm_talk"
    speech = re.sub(r"\[ACTION:[^\]]*\]", " ", raw, flags=re.IGNORECASE)
    speech = re.sub(r"\s+", " ", speech).strip()
    return act, speech


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="llama3.2", help="Local Ollama model tag (e.g. llama3.2, qwen2.5, gemma3)")
    ap.add_argument("--ollama-url", default=OLLAMA_HTTP)
    ap.add_argument("--soma-url", default=SOMA_HTTP)
    args = ap.parse_args()

    st = http_json(f"{args.soma_url}/api/body/status")
    print(f"Connected to SomaLM ({st['active_brain']}) + Ollama ({args.model}).")
    print("Type a message (or `/shove` to hit the body with a 100N physical impulse, `/quit` to exit):\n")

    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        user_in = input("You > ").strip()
        if not user_in:
            continue
        if user_in.lower() in ("/quit", "exit", "quit"):
            break
        if user_in.lower().startswith("/shove"):
            evt = http_json(f"{args.soma_url}/api/body/act", {"shove_n": [95.0, -40.0]})
            print(f"  [Physical Impact Applied] {evt}")
            user_in = "[Sensory Interrupt: Someone just shoved your chest sideways with 103N of force while you were standing!]"

        body_now = http_json(f"{args.soma_url}/api/body/status")
        sensory_prefix = (
            f"[Live Proprioception: {body_now['heart_rate_bpm']} BPM, "
            f"foot_load_LR={body_now['foot_load_lr']}, spine_pitch={body_now['chest_pitch_deg']} deg] "
        )
        history.append({"role": "user", "content": sensory_prefix + user_in})

        res = http_json(
            f"{args.ollama_url.rstrip('/')}/api/chat",
            {"model": args.model, "messages": history, "stream": False},
            timeout=60.0,
        )
        raw_reply = res.get("message", {}).get("content", "")
        history.append({"role": "assistant", "content": raw_reply})

        act, speech = parse_action(raw_reply)
        http_json(f"{args.soma_url}/api/body/act", {"action": act, "text": speech})
        print(f"Soma [{act}] > {speech}\n")


if __name__ == "__main__":
    main()
