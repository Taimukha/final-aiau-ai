import os
import json
import logging
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from src.book_tools import (
    VALID_LANGUAGES,
    VALID_GENRES,
    search_books,
    get_book_details
)


PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

MAX_TOOL_CALLS = 5

logger = logging.getLogger("bookmatch_agent")
logger.setLevel(logging.INFO)

if not logger.handlers:
    handler = logging.FileHandler(
        REPORTS_DIR / "agent.log",
        encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    ))
    logger.addHandler(handler)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_books",
            "description": "Search books by language, genre or keywords.",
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
                        "type": "string"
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
            "description": "Get book details using its ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "book_id": {
                        "type": "integer"
                    }
                },
                "required": ["book_id"],
                "additionalProperties": False
            }
        }
    }
]


def execute_tool(tool_name, arguments):
    logger.info("Executing tool: %s", tool_name)

    if not isinstance(arguments, dict):
        return {"error": "Tool arguments must be an object."}

    try:
        if tool_name == "search_books":
            allowed_keys = {"language", "genre", "query"}

            if not set(arguments).issubset(allowed_keys):
                return {"error": "Invalid search arguments."}

            result = search_books(**arguments)
            logger.info("search_books completed")
            return result

        elif tool_name == "get_book_details":
            if set(arguments) != {"book_id"}:
                return {"error": "A valid book_id is required."}

            result = get_book_details(arguments["book_id"])

            if result is None:
                return {"error": "Book not found."}

            logger.info("get_book_details completed")
            return result

        else:
            return {"error": "Unknown tool requested."}

    except (ValueError, TypeError, KeyError) as error:
        logger.warning("Tool validation error: %s", error)
        return {"error": str(error)}

    except Exception:
        logger.exception("Unexpected tool execution error")
        return {"error": "Tool execution failed."}


def ask_agent(user_message):

    if not isinstance(user_message, str) or not user_message.strip():
        raise ValueError("User message cannot be empty.")

    load_dotenv(PROJECT_DIR / ".env")
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("API key not found. Check your .env file.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        timeout=30.0
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are BookMatch AI, a helpful book recommendation "
                "assistant. Use available tools when appropriate. "
                "Base book information on tool results. "
                "Do not invent books or catalog information. "
                "Explain tool errors clearly."
            )
        },
        {
            "role": "user",
            "content": user_message.strip()
        }
    ]

    try:
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        if not response.choices:
            raise RuntimeError("AI returned an empty response.")

        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            logger.info("AI responded without using a tool")
            return assistant_message

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        for index, tool_call in enumerate(assistant_message.tool_calls):

            if index >= MAX_TOOL_CALLS:
                tool_result = {
                    "error": "Tool execution limit reached."
                }
            else:
                try:
                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    tool_result = execute_tool(
                        tool_call.function.name,
                        arguments
                    )

                except (json.JSONDecodeError, TypeError):
                    tool_result = {
                        "error": "Invalid tool arguments."
                    }

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(
                    tool_result,
                    ensure_ascii=False
                )
            })

        final_response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=TOOLS,
            tool_choice="none"
        )

        if not final_response.choices:
            raise RuntimeError("AI returned an empty final response.")

        logger.info("AI generated final response")
        return final_response.choices[0].message

    except OpenAIError as error:
        logger.exception("OpenRouter API error")
        raise RuntimeError(
            "AI service is temporarily unavailable. "
            "Check your API connection and try again."
        ) from error

    except RuntimeError:
        raise

    except Exception as error:
        logger.exception("Unexpected agent error")
        raise RuntimeError(
            "An unexpected error occurred in BookMatch AI."
        ) from error
