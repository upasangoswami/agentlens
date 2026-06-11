"""Tests for LLM client (mocked — no live API calls)."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from agentlens.llm import LLMClient


@patch("agentlens.llm.litellm.completion")
def test_complete_returns_content(mock_completion: MagicMock) -> None:
    mock_message = MagicMock()
    mock_message.content = "Analysis complete."
    mock_message.tool_calls = None
    mock_completion.return_value.choices = [MagicMock(message=mock_message)]
    mock_completion.return_value.model_dump.return_value = {}

    client = LLMClient(model="ollama/test")
    response = client.complete("Summarize null rates.")

    assert response.content == "Analysis complete."
    assert response.tool_calls == []
    mock_completion.assert_called_once()
