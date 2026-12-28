#!/usr/bin/env python3
"""Generate images via the OpenAI image API (no third-party deps).

Reads OPENAI_API_KEY from the environment or from the .env file in the repo root.
Saves PNG(s) to generated/ (gitignored).

Usage:
    uv run python scripts/gen_image.py "a cinematic storyboard panel of ..."
    uv run python scripts/gen_image.py "..." --out generated/frame01.png --size 1536x1024
    uv run python scripts/gen_image.py "..." --n 2 --quality high

Notes:
    --size accepts: 1024x1024 (square), 1536x1024 (landscape), 1024x1536 (portrait), auto
    --model defaults to gpt-image-1 (current OpenAI image model). Override with --model if
            your account has access to a newer one (e.g. gpt-image-1.5 / gpt-image-2).
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"
OUT_DIR = ROOT / "generated"
API_URL = "https://api.openai.com/v1/images/generations"


def load_api_key() -> str:
    key = os.environ.get("OPENAI_API_KEY")
    if not key and ENV_PATH.exists():
        for line in ENV_PATH.read_text().splitlines():
            line = line.strip()
            if line.startswith("OPENAI_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
                break
    if not key:
        sys.exit(
            "ERROR: OPENAI_API_KEY not found.\n"
            f"Add a line to {ENV_PATH} like:\n    OPENAI_API_KEY=sk-...\n"
            "or export it in your shell."
        )
    return key


def generate(args) -> None:
    key = load_api_key()
    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "n": args.n,
        "size": args.size,
    }
    if args.quality:
        payload["quality"] = args.quality

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        sys.exit(f"API error {e.code}: {body}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}")

    OUT_DIR.mkdir(exist_ok=True)
    items = data.get("data", [])
    if not items:
        sys.exit(f"No image returned. Raw response: {json.dumps(data)[:500]}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    written = []
    for i, item in enumerate(items):
        b64 = item.get("b64_json")
        if not b64:
            continue
        if args.out and len(items) == 1:
            out_path = Path(args.out)
            if not out_path.is_absolute():
                out_path = ROOT / out_path
        else:
            suffix = f"-{i+1}" if len(items) > 1 else ""
            out_path = OUT_DIR / f"img-{stamp}{suffix}.png"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(base64.b64decode(b64))
        written.append(out_path)

    for p in written:
        print(p)


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate images via the OpenAI image API.")
    ap.add_argument("prompt", help="Text prompt describing the image.")
    ap.add_argument("--out", help="Output path (single image only). Default: generated/img-<timestamp>.png")
    ap.add_argument("--size", default="1536x1024",
                    help="1024x1024 | 1536x1024 | 1024x1536 | auto (default: 1536x1024)")
    ap.add_argument("--model", default="gpt-image-1", help="Image model id (default: gpt-image-1)")
    ap.add_argument("--n", type=int, default=1, help="Number of images (default: 1)")
    ap.add_argument("--quality", choices=["low", "medium", "high", "auto"],
                    help="Render quality (gpt-image-1).")
    generate(ap.parse_args())


if __name__ == "__main__":
    main()
