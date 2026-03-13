"""
LLM provider implementations.

This package contains concrete implementations of the LLMInterface for various providers.
Imports are lazy to avoid pulling in heavy SDKs (openai, anthropic, etc.) at module load time.
"""


def __getattr__(name: str):
    _providers = {
        "AnthropicLLM": ".anthropic_llm",
        "ClaudeCodeLLM": ".claude_code_llm",
        "CodexLLM": ".codex_llm",
        "GeminiLLM": ".gemini_llm",
        "MockLLM": ".mock_llm",
        "OpenAICompatibleLLM": ".openai_compatible_llm",
    }
    if name in _providers:
        import importlib

        module = importlib.import_module(_providers[name], __package__)
        return getattr(module, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = ["AnthropicLLM", "ClaudeCodeLLM", "CodexLLM", "GeminiLLM", "MockLLM", "OpenAICompatibleLLM"]
