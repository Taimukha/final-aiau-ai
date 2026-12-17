import pytest

from src.agent import execute_tool, ask_agent


# Test 1: Search books using a tool
def test_execute_search_books():
    result = execute_tool(
        "search_books",
        {"language": "English"}
    )
    assert isinstance(result, list)
    assert len(result) == 10


# Test 2: Get book details using a tool
def test_execute_get_book_details():
    result = execute_tool(
        "get_book_details",
        {"book_id": 1}
    )
    assert result["title"] == "Атом әдеттер"


# Test 3: Handle a book that does not exist
def test_execute_missing_book():
    result = execute_tool(
        "get_book_details",
        {"book_id": 999}
    )
    assert "error" in result


# Test 4: Handle an unknown tool
def test_execute_unknown_tool():
    result = execute_tool("unknown_tool", {})
    assert "error" in result


# Test 5: Reject invalid tool arguments
def test_execute_invalid_arguments():
    result = execute_tool(
        "search_books",
        {"language": "Korean"}
    )
    assert "error" in result


# Test 6: Reject unexpected arguments
def test_execute_unexpected_arguments():
    result = execute_tool(
        "search_books",
        {"language": "English", "admin": True}
    )
    assert "error" in result


# Test 7: Reject empty user message
def test_ask_agent_empty_message():
    with pytest.raises(ValueError):
        ask_agent("")


# Test 8: Reject non-string user message
def test_ask_agent_invalid_message_type():
    with pytest.raises(ValueError):
        ask_agent(123)


# Test 9: Reject missing book_id
def test_execute_missing_book_id():
    result = execute_tool("get_book_details", {})
    assert "error" in result


# Test 10: Reject invalid book_id type
def test_execute_invalid_book_id_type():
    result = execute_tool(
        "get_book_details",
        {"book_id": "one"}
    )
    assert "error" in result


# Test 11: Reject non-object arguments
def test_execute_non_object_arguments():
    result = execute_tool(
        "search_books",
        "English"
    )
    assert "error" in result


# Test 12: Handle unexpected tool execution errors
def test_execute_unexpected_error(monkeypatch):
    def broken_search(**kwargs):
        raise RuntimeError("Database unavailable")

    monkeypatch.setattr("src.agent.search_books", broken_search)

    result = execute_tool(
        "search_books",
        {"language": "English"}
    )

    assert "error" in result
    assert result["error"] == "Tool execution failed."


# Test 13: Handle missing API key
def test_ask_agent_missing_api_key(monkeypatch):
    monkeypatch.setattr("src.agent.os.getenv", lambda key: None)

    with pytest.raises(ValueError, match="API key not found"):
        ask_agent("Hello")


# Test 14: Handle OpenRouter API errors
def test_ask_agent_api_error(monkeypatch):
    from types import SimpleNamespace

    class FakeAPIError(Exception):
        pass

    def fake_create(**kwargs):
        raise FakeAPIError("API connection failed")

    fake_client = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(create=fake_create)
        )
    )

    monkeypatch.setattr("src.agent.os.getenv", lambda key: "test-api-key")
    monkeypatch.setattr("src.agent.OpenAI", lambda **kwargs: fake_client)
    monkeypatch.setattr("src.agent.OpenAIError", FakeAPIError)

    with pytest.raises(
        RuntimeError,
        match="AI service is temporarily unavailable"
    ):
        ask_agent("Recommend a book")
