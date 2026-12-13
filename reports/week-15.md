# Week 15 — Reliability and Guardrails

## 1. Completed Work

During Week 15, I improved the reliability and input validation of the BookMatch AI assistant.

The following improvements were implemented:

- Added validation for user messages.
- Added validation for tool arguments.
- Added handling for unknown tools.
- Added handling for missing books.
- Added error handling for invalid language and book ID values.
- Added protection against unexpected tool execution errors.
- Added API key validation.
- Added a maximum tool execution limit.

## 2. Testing

Expanded the automated test coverage from 9 to 22 tests.

Test results:

- Book tools tests: 9 passed.
- Agent tests: 13 passed.
- Total: 22 passed.

All tests passed successfully using pytest.

## 3. Reliability Improvements

The assistant now handles invalid inputs and unexpected tool errors without crashing during tool execution.

It returns clear error messages for invalid tool arguments, unknown tools, missing books, and unexpected execution errors.

The system also checks whether the OpenRouter API key is available before sending requests.

## 4. Problems and Solutions

**Problem:** Some invalid tool arguments caused exceptions.

**Solution:** Added input validation and exception handling in the `execute_tool()` function.

**Problem:** The assistant accepted empty or invalid user messages.

**Solution:** Added validation in the `ask_agent()` function.

**Problem:** Test coverage was limited.

**Solution:** Added 13 agent tests, increasing the total number of tests to 22.

## 5. What I Learned

During this week, I learned how to improve application reliability through input validation, exception handling, and automated testing.

I also learned how to use pytest fixtures such as `monkeypatch` to simulate unexpected errors and test API key validation without making real API requests.

## 6. Next Week

Next week, I will evaluate and improve the BookMatch AI assistant, review its functionality, and prepare the project for final submission.