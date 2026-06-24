# ⚠️  Les notebooks chargent la clé depuis api_key.txt (créé par l'apprenant).
# Ce module api_calls.py charge depuis api_key.txt aussi (même mécanisme).
# En production : utiliser un secret manager, pas un fichier texte.

"""
Utilitaire d'appel API multi-provider pour les TPs GenAI Tech Integration.

Ce module est FOURNI COMPLET -- les apprenants n'ont rien à y modifier.
Il sert de référence pour les modules 3 et suivants.

Providers supportés :
- OpenAI (via api.openai.com)
- OpenRouter (via openrouter.ai/api)
- Tout provider exposant une surface compatible OpenAI (/v1/chat/completions)

Usage :
    1. Créer un fichier .env avec la clé API :
       OPENAI_API_KEY=sk-...    ou    OPENROUTER_API_KEY=sk-or-...
    2. Importer depuis un notebook ou script
"""

import os
import json
import time
import asyncio
from typing import Any

# ── Chargement lazy de la clé API ──────────────────────────

_api_key_loaded: str | None = None
_provider_config: dict[str, str] | None = None


def _load_api_key() -> str:
    """Charge la clé API depuis .env ou les variables d'environnement."""
    global _api_key_loaded, _provider_config

    if _api_key_loaded is not None:
        return _api_key_loaded

    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    candidates: list[tuple[str, str, str]] = [
        ("OPENAI_API_KEY", "https://api.openai.com/v1", "openai"),
        ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1", "openrouter"),
        ("LLM_API_KEY", "https://api.openai.com/v1", "openai"),
    ]
    for var, url, name in candidates:
        key = os.getenv(var)
        if key:
            _api_key_loaded = key
            _provider_config = {"base_url": url, "provider": name}
            return key

    raise RuntimeError(
        "Aucune clé API trouvée. Créez un .env avec OPENAI_API_KEY "
        "ou OPENROUTER_API_KEY."
    )


def get_provider() -> str:
    """Retourne le provider détecté (openai, openrouter, ...)."""
    _load_api_key()
    return _provider_config["provider"] if _provider_config else "inconnu"


# ── Approche A : HTTP brut avec requests (synchrone) ───────

def call_api_sync_requests(
    messages: list[dict[str, str]],
    model: str = "gpt-4.1-mini",
    temperature: float = 0.7,
    max_tokens: int = 256,
    stream: bool = False,
) -> dict[str, Any]:
    """Appel API synchrone bas niveau via requests."""
    import requests

    api_key = _load_api_key()
    base_url = _provider_config["base_url"]

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": stream,
    }

    response = requests.post(
        f"{base_url}/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=60,
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Erreur API ({response.status_code}): {response.text[:400]}"
        )

    data = response.json()
    choice = data["choices"][0]

    return {
        "response_text": choice["message"]["content"],
        "model": data.get("model", model),
        "usage": data.get("usage", {}),
        "finish_reason": choice.get("finish_reason", ""),
    }


# ── Approche B : SDK openai (synchrone) ────────────────────

def call_api_sync_sdk(
    messages: list[dict[str, str]],
    model: str = "gpt-4.1-mini",
    temperature: float = 0.7,
    max_tokens: int = 256,
    stream: bool = False,
) -> dict[str, Any]:
    """Appel API synchrone via le SDK openai."""
    from openai import OpenAI

    api_key = _load_api_key()
    base_url = _provider_config["base_url"]

    client = OpenAI(base_url=base_url, api_key=api_key)

    completion = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=stream,
    )

    return {
        "response_text": completion.choices[0].message.content or "",
        "model": completion.model,
        "usage": completion.usage.model_dump() if completion.usage else {},
        "finish_reason": completion.choices[0].finish_reason or "",
    }


# ── Approche C : SDK openai (asynchrone) ───────────────────

async def call_api_async_sdk(
    messages: list[dict[str, str]],
    model: str = "gpt-4.1-mini",
    temperature: float = 0.7,
    max_tokens: int = 256,
    stream: bool = False,
) -> dict[str, Any]:
    """Appel API asynchrone via AsyncOpenAI."""
    from openai import AsyncOpenAI

    api_key = _load_api_key()
    base_url = _provider_config["base_url"]

    client = AsyncOpenAI(base_url=base_url, api_key=api_key)

    completion = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=stream,
    )

    return {
        "response_text": completion.choices[0].message.content or "",
        "model": completion.model,
        "usage": completion.usage.model_dump() if completion.usage else {},
        "finish_reason": completion.choices[0].finish_reason or "",
    }


# ── Approche D : Streaming avec reconstruction (asynchrone) ─

async def call_api_stream(
    messages: list[dict[str, str]],
    model: str = "gpt-4.1-mini",
    temperature: float = 0.7,
    max_tokens: int = 256,
) -> dict[str, Any]:
    """Appel API en streaming, reconstruction du message complet."""
    from openai import AsyncOpenAI

    api_key = _load_api_key()
    base_url = _provider_config["base_url"]

    client = AsyncOpenAI(base_url=base_url, api_key=api_key)
    stream = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
    )

    buffer: list[str] = []
    finish_reason = ""
    usage: dict[str, Any] = {}

    async for chunk in stream:
        delta = chunk.choices[0].delta
        if delta.content:
            buffer.append(delta.content)
        if chunk.choices[0].finish_reason:
            finish_reason = chunk.choices[0].finish_reason
        if chunk.usage:
            usage = chunk.usage.model_dump()

    return {
        "response_text": "".join(buffer),
        "model": model,
        "usage": usage,
        "finish_reason": finish_reason,
    }


# ── Utilitaires communs ────────────────────────────────────

def make_messages(
    system_prompt: str | None,
    user_message: str,
    history: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """Construit une liste de messages au format chat.

    Ordre : system → historique → user courant.
    """
    messages: list[dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": user_message})
    return messages


def compute_cost(
    usage: dict[str, int],
    model: str = "gpt-4.1-mini",
) -> dict[str, float]:
    """Estime le coût d'un appel (prix indicatifs mai 2026)."""
    pricing: dict[str, tuple[float, float]] = {
        "gpt-4.1-mini": (0.15, 0.60),
        "gpt-4.1": (2.00, 8.00),
        "gpt-4o": (2.50, 10.00),
        "claude-3.5-haiku": (0.80, 4.00),
        "claude-3.5-sonnet": (3.00, 15.00),
        "gemini-2.0-flash": (0.10, 0.40),
        "openai/gpt-4.1-mini": (0.15, 0.60),
        "anthropic/claude-3.5-haiku": (0.80, 4.00),
        "google/gemini-2.0-flash-001": (0.10, 0.40),
    }
    in_price, out_price = pricing.get(model, (1.00, 5.00))
    in_tokens = usage.get("input_tokens", 0)
    out_tokens = usage.get("output_tokens", 0)
    return {
        "input_cost": round((in_tokens / 1_000_000) * in_price, 6),
        "output_cost": round((out_tokens / 1_000_000) * out_price, 6),
        "total_cost": round(
            (in_tokens / 1_000_000) * in_price
            + (out_tokens / 1_000_000) * out_price,
            6,
        ),
    }


# ── Auto-test ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Auto-test api_calls.py ===\n")

    try:
        key = _load_api_key()
        print(f"[OK] Clé chargée | provider={get_provider()}")
    except RuntimeError as e:
        print(f"[SKIP] {e}")
        exit(0)

    msgs = make_messages(
        system_prompt="Réponds en une phrase.",
        user_message="Qu'est-ce qu'une API ?",
    )
    result = call_api_sync_sdk(msgs, temperature=0.2, max_tokens=64)
    print(f"[OK] Réponse : {result['response_text'][:120]}")
    print(f"[OK] Tokens  : {result['usage']}")
