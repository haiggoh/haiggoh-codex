#!/usr/bin/env python3
"""Send one bounded prompt to an OpenAI-compatible local chat endpoint."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def endpoint_url(base_url: str) -> str:
    """Normalize a local server base URL to its chat-completions endpoint."""
    clean = base_url.rstrip("/")
    if clean.endswith("/chat/completions"):
        return clean
    if clean.endswith("/v1"):
        return f"{clean}/chat/completions"
    return f"{clean}/v1/chat/completions"


def build_payload(model: str, prompt: str, system: str | None) -> dict[str, Any]:
    messages: list[dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    return {"model": model, "messages": messages, "stream": False}


def response_content(payload: dict[str, Any]) -> str:
    try:
        content = payload["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError("response does not contain choices[0].message.content") from error
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(part.get("text", "") for part in content if isinstance(part, dict))
    raise ValueError("response content is not text")


def dispatch(url: str, api_key: str | None, payload: dict[str, Any], timeout: float) -> str:
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    request = Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urlopen(request, timeout=timeout) as response:  # nosec B310: user configures the local endpoint
        decoded = json.loads(response.read().decode("utf-8"))
    return response_content(decoded)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=os.getenv("LOCAL_OFFLOAD_BASE_URL"), help="Local server URL; defaults to LOCAL_OFFLOAD_BASE_URL.")
    parser.add_argument("--api-key", default=os.getenv("LOCAL_OFFLOAD_API_KEY"), help="Optional local endpoint key; defaults to LOCAL_OFFLOAD_API_KEY.")
    parser.add_argument("--model", required=True, help="Model identifier accepted by the local server.")
    prompt = parser.add_mutually_exclusive_group(required=True)
    prompt.add_argument("--prompt", help="Bounded task text.")
    prompt.add_argument("--prompt-file", type=Path, help="UTF-8 file containing bounded task text.")
    parser.add_argument("--system", help="Optional concise system instruction.")
    parser.add_argument("--timeout", type=float, default=120, help="Request timeout in seconds (default: 120).")
    parser.add_argument("--output", type=Path, help="Write the text result to this file.")
    parser.add_argument("--dry-run", action="store_true", help="Print request metadata without making a network call.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.base_url:
        print("error: set --base-url or LOCAL_OFFLOAD_BASE_URL", file=sys.stderr)
        return 2
    if args.timeout <= 0:
        print("error: --timeout must be greater than zero", file=sys.stderr)
        return 2
    try:
        prompt = args.prompt if args.prompt is not None else args.prompt_file.read_text(encoding="utf-8")
    except OSError as error:
        print(f"error: cannot read prompt file: {error}", file=sys.stderr)
        return 2
    payload = build_payload(args.model, prompt, args.system)
    url = endpoint_url(args.base_url)
    if args.dry_run:
        print(json.dumps({"url": url, "payload": payload}, indent=2))
        return 0
    try:
        content = dispatch(url, args.api_key, payload, args.timeout)
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        print(f"error: local endpoint returned HTTP {error.code}: {detail}", file=sys.stderr)
        return 1
    except (URLError, TimeoutError, json.JSONDecodeError, ValueError) as error:
        print(f"error: local dispatch failed: {error}", file=sys.stderr)
        return 1
    if args.output:
        args.output.write_text(content, encoding="utf-8")
    print(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
