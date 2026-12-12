"""
SillyTavern / OpenAI-Compatible Local Body Bridge (`examples/sillytavern_body_bridge.py`)

Gives any SillyTavern character card (plus your favorite custom `.VRM` avatar!)
a live 60 FPS physical body inside `SomaStudio` without modifying SillyTavern's code.

How it works:
  1. Launch `SomaStudio.exe` and drag-and-drop your character's `.vrm` file onto the viewport.
  2. Run this bridge pointing to your upstream LLM (local Ollama, OpenRouter, xAI, OpenAI, etc.):
       python examples/sillytavern_body_bridge.py --upstream http://127.0.0.1:11434/v1
  3. In SillyTavern -> API Connections -> Chat Completion -> Custom (OpenAI-compatible):
       API URL: `http://127.0.0.1:7865/v1`
  4. As your character replies in SillyTavern, the bridge infers physical motor intent in real time
     and drives your `.VRM` body's balance, gaze, hands, walking, and gestures at 60 FPS!
"""
from __future__ import annotations

import argparse
import json
import re
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SOMA_URL = "http://127.0.0.1:7861"


def infer_action_from_rp_text(text: str) -> tuple[str, str]:
    m = re.search(r"\[ACTION:\s*([a-zA-Z0-9_]+)\s*\]", text, flags=re.IGNORECASE)
    if m:
        clean = re.sub(r"\[ACTION:[^\]]*\]", " ", text, flags=re.IGNORECASE).strip()
        return m.group(1).lower(), clean

    low = text.lower()
    if any(k in low for k in ("waves", "waving", "hello!", "hey there", "hi there")):
        return "wave", text
    if any(k in low for k in ("bows", "curtsies", "my pleasure", "thank you")):
        return "bow", text
    if any(k in low for k in ("looks at my hands", "stares at her hands", "fingers")):
        return "look_hands", text
    if any(k in low for k in ("walks forward", "steps closer", "strides", "approaches")):
        return "walk_forward", text
    if any(k in low for k in ("turns left", "glances left")):
        return "turn_left", text
    if any(k in low for k in ("turns right", "glances right")):
        return "turn_right", text
    if any(k in low for k in ("stumbles", "catches balance", "steadies", "shove")):
        return "catch_balance", text
    if any(k in low for k in ("raises a hand", "points up", "listen up", "wait!")):
        return "raise_hand", text
    return "weigh_options" if len(text) > 90 else "calm_talk", text


def trigger_soma_body(soma_url: str, reply_text: str) -> None:
    if not reply_text.strip():
        return
    act, spoken = infer_action_from_rp_text(reply_text)
    subtitle = re.sub(r"\*[^*]+\*", " ", spoken)
    subtitle = re.sub(r"\s+", " ", subtitle).strip()[:180]
    try:
        req = urllib.request.Request(
            f"{soma_url}/api/body/act",
            data=json.dumps({"action": act, "text": subtitle or spoken[:160]}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        urllib.request.urlopen(req, timeout=1.5).read()
    except Exception:
        pass


def make_handler(upstream_base: str, soma_url: str):
    class BridgeHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            pass

        def do_GET(self):
            target = upstream_base.rstrip("/") + self.path.replace("/v1", "", 1) if upstream_base.endswith("/v1") else upstream_base.rstrip("/") + self.path
            try:
                req = urllib.request.Request(target, headers={"Authorization": self.headers.get("Authorization", "")})
                with urllib.request.urlopen(req, timeout=15.0) as r:
                    raw = r.read()
                    self.send_response(r.status)
                    self.send_header("Content-Type", r.headers.get("Content-Type", "application/json"))
                    self.end_headers()
                    self.wfile.write(raw)
            except Exception as e:
                self.send_response(502)
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode("utf-8"))

        def do_POST(self):
            n = int(self.headers.get("Content-Length", "0"))
            body_bytes = self.rfile.read(n)
            try:
                payload = json.loads(body_bytes.decode("utf-8"))
            except Exception:
                payload = {}

            # Force non-streaming JSON or relay cleanly so we can trigger synchronous body motion
            is_stream = bool(payload.get("stream", False))
            if is_stream:
                payload["stream"] = False
                body_bytes = json.dumps(payload).encode("utf-8")

            sub_path = self.path[3:] if (upstream_base.endswith("/v1") and self.path.startswith("/v1")) else self.path
            target = upstream_base.rstrip("/") + sub_path
            headers = {"Content-Type": "application/json"}
            if self.headers.get("Authorization"):
                headers["Authorization"] = self.headers["Authorization"]

            try:
                req = urllib.request.Request(target, data=body_bytes, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=90.0) as r:
                    resp_bytes = r.read()
                    data = json.loads(resp_bytes.decode("utf-8"))
                    content = (
                        data.get("choices", [{}])[0].get("message", {}).get("content", "")
                        or data.get("choices", [{}])[0].get("text", "")
                    )
                    trigger_soma_body(soma_url, content)

                    if is_stream:
                        self.send_response(200)
                        self.send_header("Content-Type", "text/event-stream")
                        self.end_headers()
                        chunk = {
                            "id": data.get("id", "chatcmpl-soma"),
                            "object": "chat.completion.chunk",
                            "choices": [{"index": 0, "delta": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
                        }
                        self.wfile.write(f"data: {json.dumps(chunk)}\n\ndata: [DONE]\n\n".encode("utf-8"))
                    else:
                        self.send_response(200)
                        self.send_header("Content-Type", "application/json")
                        self.end_headers()
                        self.wfile.write(resp_bytes)
            except Exception as e:
                self.send_response(502)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode("utf-8"))

    return BridgeHandler


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=7865, help="Local OpenAI-compatible bridge port for SillyTavern")
    ap.add_argument("--upstream", default="http://127.0.0.1:11434/v1", help="Upstream OpenAI-compatible base URL (Ollama, OpenRouter, xAI, OpenAI)")
    ap.add_argument("--soma-url", default=SOMA_URL)
    args = ap.parse_args()

    srv = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(args.upstream, args.soma_url))
    print(f"[SomaLM SillyTavern Bridge Ready] Point SillyTavern OpenAI Custom URL -> http://127.0.0.1:{args.port}/v1")
    print(f"Forwarding LLM calls to -> {args.upstream} | Driving 60 FPS VRM Body -> {args.soma_url}")
    srv.serve_forever()


if __name__ == "__main__":
    main()
