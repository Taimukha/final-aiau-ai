# Week 13 Progress Report — Tool Integration

## 1. Weekly Goal

The goal of Week 13 is to integrate callable tools into BookMatch AI and enable the LLM to select tools based on user requests.

## 2. Planned Tools

### Tool 1: search_books

- Search books in the local catalog.
- Filter books by language, genre, and keywords.
- Return matching books.

### Tool 2: get_book_details

- Retrieve detailed information about a book.
- Use the book ID as an argument.
- Return book information or indicate when the book is not found.

## 3. Planned Tool-Calling Workflow

1. The user sends a request to BookMatch AI.
2. The LLM determines whether a tool is needed.
3. The LLM selects the appropriate tool.
4. Python validates the tool arguments.
5. Python executes the selected function.
6. The tool result is returned to the LLM.
7. The LLM generates a response based on the result.

## 4. Implementation Status

The book search functions and book catalog have already been implemented.

The next step is to connect these functions to the LLM through a tool-calling workflow.

Tool selection and execution will be implemented and tested during this week.

## 5. Next Steps

- Define tool schemas.
- Integrate tool calling with OpenRouter.
- Validate tool arguments.
- Execute tools based on LLM requests.
- Test tool selection and execution.
- Log tool activity.
