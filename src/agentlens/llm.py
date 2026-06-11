"""Unified LLM abstraction supporting Bedrock, Ollama, and other providers via LiteLLM."""

from __future__ import annotations

import json
import os
from typing import Any

import litellm
from pydantic import BaseModel, Field


class LLMResponse(BaseModel):
    """Structured response from an LLM call."""

    content: str
    tool_calls: list[dict[str, Any]] = Field(default_factory=list)
    raw: dict[str, Any] = Field(default_factory=dict)


class LLMClient:
    """Provider-agnostic LLM client with optional tool calling."""

    def __init__(
        self,
        model: str | None = None,
        *,
        api_base: str | None = None,
        temperature: float = 0.0,
    ) -> None:
        self.model = model or os.getenv("AGENTLENS_LLM_MODEL", "ollama/llama3.2")
        self.api_base = api_base or os.getenv("AGENTLENS_LLM_API_BASE")
        self.temperature = temperature

    def complete(
        self,
        prompt: str,
        *,
        system: str | None = None,
        tools: list[dict[str, Any]] | None = None,
        response_format: type[BaseModel] | None = None,
    ) -> LLMResponse:
        messages: list[dict[str, str]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        kwargs: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
        }
        if self.api_base:
            kwargs["api_base"] = self.api_base
        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = "auto"
        if response_format is not None:
            kwargs["response_format"] = response_format

        response = litellm.completion(**kwargs)
        message = response.choices[0].message
        tool_calls = []
        if getattr(message, "tool_calls", None):
            for call in message.tool_calls:
                tool_calls.append(
                    {
                        "id": call.id,
                        "name": call.function.name,
                        "arguments": json.loads(call.function.arguments),
                    }
                )

        content = message.content or ""
        if response_format is not None and content:
            parsed = response_format.model_validate_json(content)
            content = parsed.model_dump_json()

        return LLMResponse(
            content=content,
            tool_calls=tool_calls,
            raw=response.model_dump() if hasattr(response, "model_dump") else {},
        )


def call_llm(
    prompt: str,
    tools: list[dict[str, Any]] | None = None,
    *,
    model: str | None = None,
    system: str | None = None,
) -> LLMResponse:
    """Convenience wrapper for one-off LLM calls."""
    client = LLMClient(model=model)
    return client.complete(prompt, system=system, tools=tools)
