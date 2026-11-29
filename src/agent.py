
import os
import json
import logging
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from src.book_tools import (
    VALID_LANGUAGES,
    VALID_GENRES,
    search_books,
    get_book_details
)


# Logging configuration
LOG_DIR = Path(__file__).resolve().parent.parent / "reports"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "agent.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


# Available tools for the AI agent
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_books",
            "description": (
                "Search books by language, genre or keywords. "
                "Use only filters provided by the user. "
                "Do not invent unnecessary search keywords."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "language": {
                        "type": "string",
                        "enum": VALID_LANGUAGES
                    },
                    "genre": {
                        "type": "string",
                        "enum": VALID_GENRES
                    },
                    "query": {
                        "type": "string",
                        "description": "Optional search keyword."
                    }
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_book_details",
            "description": "Get detailed information about a book using its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "book_id": {
                        "type": "integer",
                        "description": "The ID of the book."
                    }
                },
                "required": ["book_id"],
                "additionalProperties": False
            }
        }
    }
]


# Execute the selected tool
def execute_tool(tool_name, arguments):

    logger.info("Executing tool: %s", tool_name)

    if tool_name == "search_books":
        return search_books(**arguments)

    elif tool_name == "get_book_details":
        return get_book_details(**arguments)

    else:
        raise ValueError(f"Unknown tool: {tool_name}")


# Main AI agent
def ask_agent(user_message):

    logger.info("User request: %s", user_message)

    # Load API key
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        logger.error("API key not found")
        raise ValueError("API key not found.")

    # Create OpenRouter client
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    # Conversation messages
    messages = [
        {
            "role": "system",
            "content": (
                "You are BookMatch AI, a helpful book recommendation assistant. "
                "Use available tools when the user asks to search for books "
                "or retrieve book details. "
                "Use only filters provided by the user. "
                "Do not invent query keywords when language and genre "
                "are sufficient for the search. "
                "After receiving tool results, answer in normal text. "
                "Recommend suitable books and explain why they match."
            )
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    # First API call: AI selects a tool
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

    assistant_message = response.choices[0].message

    # Save AI response
    messages.append(assistant_message)

    # Execute selected tools
    if assistant_message.tool_calls:

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name

            try:
                arguments = json.loads(
                    tool_call.function.arguments
                )

                logger.info("Tool called: %s", tool_name)
                logger.info("Arguments: %s", arguments)

                result = execute_tool(
                    tool_name,
                    arguments
                )

                logger.info("Tool result: %s", result)

            except (ValueError, TypeError) as error:

                result = {
                    "error": str(error)
                }

                logger.exception("Tool execution failed")

            # Return tool result to the AI
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(
                    result,
                    ensure_ascii=False
                )
            })

        # Second API call: AI generates final answer
        final_response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tool_choice="none"
        )

        logger.info("Final AI response generated")

        return final_response.choices[0].message

    logger.info("No tool call was made")

    # Return normal response if no tool was selected
    return assistant_message
