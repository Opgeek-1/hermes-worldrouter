"""WorldRouter provider profile for Hermes Agent.

Registers WorldRouter (https://www.worldrouter.ai) as a provider over its
OpenAI-compatible Chat Completions endpoint. Credential resolution, the
``/model`` picker, ``hermes doctor`` and the ``--provider`` flag all wire up
from the provider registry, so this plugin touches no core files.

Model ids are bare (``deepseek-v4-flash``, ``claude-sonnet-5-5``,
``gemini-4-neon`` …). The live catalog comes from
``GET https://inference-api.worldrouter.ai/v1/models`` with the user's key;
``fallback_models`` is only shown when that catalog is unreachable.
"""

from __future__ import annotations

import dataclasses
import logging
from typing import Any

from providers import register_provider
from providers.base import ProviderProfile

logger = logging.getLogger(__name__)

PROVIDER_ID = "worldrouter"
API_KEY_ENV = "WORLDROUTER_API_KEY"
BASE_URL_ENV = "WORLDROUTER_BASE_URL"
BASE_URL = "https://inference-api.worldrouter.ai/v1"
VERSION = "0.1.0"


def _supported_kwargs(cls: type, kwargs: dict[str, Any]) -> dict[str, Any]:
    """Drop profile fields the installed Hermes build does not define.

    Passing a field an older build lacks raises ``TypeError`` at import, which
    the plugin loader swallows, so the provider would silently fail to
    register. Filtering to the fields this build knows degrades gracefully.
    """
    try:
        known = {field.name for field in dataclasses.fields(cls)}
    except TypeError:  # pragma: no cover - non-dataclass profile base
        return dict(kwargs)
    dropped = sorted(set(kwargs) - known)
    if dropped:
        logger.debug("worldrouter: this Hermes build has no profile field(s) %s, skipping", ", ".join(dropped))
    return {key: value for key, value in kwargs.items() if key in known}


PROFILE_FIELDS: dict[str, Any] = {
    "name": PROVIDER_ID,
    "aliases": ("world-router",),
    "display_name": "WorldRouter",
    "description": "WorldRouter: one OpenAI-compatible key for GPT, Claude, Gemini, DeepSeek and GLM",
    "signup_url": "https://www.worldrouter.ai/dashboard/api-keys",
    "env_vars": (API_KEY_ENV, BASE_URL_ENV),
    "base_url": BASE_URL,
    "hostname": "inference-api.worldrouter.ai",
    "auth_type": "api_key",
    "api_mode": "chat_completions",
    # Identifies Hermes Agent traffic in WorldRouter's per-tool usage counts.
    "default_headers": {"User-Agent": f"HermesAgent-worldrouter/{VERSION}"},
    # Inexpensive and fast; suits compression and title generation.
    "default_aux_model": "deepseek-v4-flash",
    # Shown only when the live catalog is unreachable.
    "fallback_models": (
        "deepseek-v4-flash",
        "claude-sonnet-5-5",
        "claude-opus-5-5",
        "gemini-4-neon",
        "deepseek-v4-pro",
    ),
}

worldrouter = ProviderProfile(**_supported_kwargs(ProviderProfile, PROFILE_FIELDS))

register_provider(worldrouter)
