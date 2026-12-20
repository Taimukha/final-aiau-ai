# Semester Week 17 Progress Report

## Completed Work

- Improved the Streamlit application interface and overall user experience.
- Updated the book catalog and improved book search functionality.
- Improved the AI agent's tool-calling logic and response handling.
- Improved error handling for invalid inputs and unavailable information.
- Updated automated tests to improve project reliability.
- Verified the application using the existing test suite.

## Important Commits

- Week 15: Improved reliability and added agent tests.
- Week 16: Continued improving the AI agent and application functionality.
- Week 17: Updated the application, book catalog, agent functionality, and tests.

## Current Functionality

- Users can search for books using the Streamlit application.
- The AI chatbot supports Kazakh, Russian, and English.
- The AI agent can select and execute registered tools.
- Two tools are available: `search_books` and `get_book_details`.
- The agent returns book information based on tool results.
- Invalid inputs and missing books are handled.
- Tool execution activities are recorded in a log file.
- The project includes automated tests.

## Problems Encountered

- Some book search queries did not return the expected results.
- Additional improvements were needed for error handling and input validation.
- A formatting warning was detected in `tests/test_agent.py`.

## Solutions

- Improved search logic and updated the book catalog.
- Added input validation and error handling.
- Updated automated tests to check different scenarios.
- Removed the extra blank line at the end of `tests/test_agent.py`.

## What I Learned

- How to improve an AI agent that uses tools.
- How an LLM selects and executes tools.
- How to validate tool arguments and handle errors.
- How to write and run automated tests using pytest.
- How to use Git and GitHub to track project development.

## Next Week

- Finalize the BookMatch AI project.
- Perform final application testing.
- Review the project documentation.
- Prepare the final presentation and project demonstration.
- Verify that all C-level requirements are satisfied.
