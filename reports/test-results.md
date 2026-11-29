# Week 13 — Test Results

## 1. Unit Tests

Command:

`pytest -v`

Result:

**9 passed in 0.01s**

The tests cover:
- Loading books
- Searching by language
- Searching by genre
- Retrieving book details
- Handling invalid inputs
- Handling invalid book IDs

## 2. AI Tool-Calling Test

Test request:

`Find books in English about self-development`

Expected behavior:
- AI selects `search_books`.
- Python executes the selected function.
- Matching books are returned.
- AI generates a final response.

Actual result:

**PASS**

The system successfully found *Atomic Habits* by James Clear and generated a recommendation.

## 3. Logging Test

Log file:

`reports/agent.log`

Result: **PASS**

The system successfully recorded:
- User request
- Tool selection
- Tool arguments
- Tool execution
- Tool result
- Final AI response generation

## 4. API Test

OpenRouter API response:

`HTTP 200 OK`

Result: **PASS**