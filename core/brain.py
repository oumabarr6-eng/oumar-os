"""Brain: one interface, interchangeable AI providers.

Providers are chosen by environment variables only. No key is ever hard-coded.
Default provider is ``mock`` so Oumar OS runs anywhere, instantly, for free.
"""
from __future__ import annotations

import json
import os
import urllib.request


class Brain:
    """Talk to Gemini, Groq, Claude, or a built-in mock brain."""

    def __init__(self, provider: str | None = None) -> None:
        self.provider = (provider or os.getenv("OUMAR_OS_PROVIDER", "mock")).lower()

    def think(self, system: str, prompt: str) -> str:
        if self.provider == "gemini" and os.getenv("GEMINI_API_KEY"):
            return self._gemini(system, prompt)
        if self.provider == "groq" and os.getenv("GROQ_API_KEY"):
            return self._openai_style(
                "https://api.groq.com/openai/v1/chat/completions",
                os.environ["GROQ_API_KEY"],
                os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
                system, prompt,
            )
        if self.provider == "claude" and os.getenv("ANTHROPIC_API_KEY"):
            return self._claude(system, prompt)
        return self._mock(system, prompt)

    # -- providers ---------------------------------------------------------
    def _mock(self, system: str, prompt: str) -> str:
        first = prompt.strip().splitlines()[0][:120] if prompt.strip() else "mission"
        return (
            f"[mock brain] Mission received: {first}. "
            "Plan: 1) check memory, 2) execute the highest-impact step, "
            "3) log the result, 4) report numbers, not excuses. "
            "Set OUMAR_OS_PROVIDER=gemini|groq|claude with a key for real AI."
        )

    def _post_json(self, url: str, payload: dict, headers: dict) -> dict:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json", **headers},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as resp:  # noqa: S310
            return json.loads(resp.read().decode())

    def _gemini(self, system: str, prompt: str) -> str:
        model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            f"?key={os.environ['GEMINI_API_KEY']}"
        )
        data = self._post_json(url, {"contents": [{"parts": [{"text": f"{system}\n\n{prompt}"}]}]}, {})
        return data["candidates"][0]["content"]["parts"][0]["text"]

    def _openai_style(self, url, key, model, system, prompt) -> str:
        data = self._post_json(
            url,
            {"model": model, "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ]},
            {"Authorization": f"Bearer {key}"},
        )
        return data["choices"][0]["message"]["content"]

    def _claude(self, system: str, prompt: str) -> str:
        data = self._post_json(
            "https://api.anthropic.com/v1/messages",
            {"model": os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5"),
             "max_tokens": 1024, "system": system,
             "messages": [{"role": "user", "content": prompt}]},
            {"x-api-key": os.environ["ANTHROPIC_API_KEY"],
             "anthropic-version": "2023-06-01"},
        )
        return data["content"][0]["text"]
