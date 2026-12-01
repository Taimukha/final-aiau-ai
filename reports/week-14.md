
# Week 14 — Streamlit Interface and AI Integration

## Goal
The goal of Week 14 was to develop a user-friendly web interface for BookMatch AI and connect it with the AI agent.

## Completed Tasks

### 1. Streamlit Interface
- Created a web interface using Streamlit.
- Added the BookMatch AI title and introduction.
- Added language selection: Kazakh, Russian, and English.
- Added four genre filters.
- Displayed book information, including title, author, language, genre, description, topics, and difficulty.

### 2. AI Chat Integration
- Connected the Streamlit chat interface to `ask_agent()` from `src/agent.py`.
- Integrated the AI agent with the book catalog.
- Enabled the AI to use `search_books` and `get_book_details` tools.
- Added chat history using `st.session_state`.
- Added loading indicators and error handling.

### 3. Catalog Update
- Expanded the catalog to 30 books.
- Added 10 Kazakh, 10 Russian, and 10 English books.
- Added the book "Кемел адам" by Қайрат Жолдыбайұлы.
- Checked that all book IDs are unique.

### 4. Testing
- Updated the existing unit tests for the expanded catalog.
- Successfully passed all 9 tests.
- Tested book search by language and genre.
- Tested AI tool calling through the Streamlit interface.

### 5. AI Agent Logging
Verified the agent activity through `reports/agent.log`.

Example test:
User request: "Найди книгу «Маленький принц» в каталоге и расскажи о ней."

The AI selected the `search_books` tool with the arguments:
- language: Russian
- query: Маленький принц

The Python function successfully found the book in the catalog and returned its details.

The AI then generated a final response based on the retrieved information.

## Test Results
- Total unit tests: 9
- Passed: 9
- Failed: 0
- Catalog size: 30 books
- Language distribution: 10 Kazakh, 10 Russian, 10 English

## Challenges
- Updated outdated test expectations after expanding the catalog.
- Connected the Streamlit chat interface to the Week 13 AI agent.
- Verified that the AI retrieves book information using Python tools.

## Conclusion
Week 14 successfully delivered a working Streamlit interface connected to the AI agent and the book catalog. Users can search books by language and genre and ask the AI assistant questions about books.
