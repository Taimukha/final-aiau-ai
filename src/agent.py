
import json
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from src.book_tools import search_books, get_book_details


# --------------------------------------------------
# PROJECT SETTINGS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).parent.parent

MAX_TOOL_CALLS = 5

REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

LOG_FILE = REPORTS_DIR / "agent.log"


# --------------------------------------------------
# LOGGING
# --------------------------------------------------

logger = logging.getLogger("bookmatch_agent")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


# --------------------------------------------------
# TOOL REGISTRATION
# --------------------------------------------------

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_books",
            "description": (
                "Search for books by language, genre, "
                "or keywords such as title, author, "
                "description, and topics. "
                "If the user asks what books are available, "
                "call this tool without filters. "
                "For self-development searches, use the "
                "genre Psychology & Self-development. "
                "Understand equivalent search terms in "
                "Kazakh, Russian, and English."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "language": {
                        "type": "string",
                        "description": (
                            "Book language: Kazakh, "
                            "Russian, or English."
                        )
                    },
                    "genre": {
                        "type": "string",
                        "description": "Book genre."
                    },
                    "query": {
                        "type": "string",
                        "description": (
                            "Keywords to search for in "
                            "book titles, authors, "
                            "descriptions, and topics."
                        )
                    }
                },
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_book_details",
            "description": (
                "Get complete information about a book "
                "using its book ID."
            ),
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


# --------------------------------------------------
# TOOL EXECUTION
# --------------------------------------------------

def execute_tool(tool_name, arguments):
    logger.info("Executing tool: %s", tool_name)

    if not isinstance(arguments, dict):
        logger.warning("Invalid tool arguments format")
        return {"error": "Tool arguments must be an object."}

    try:

        # SEARCH BOOKS TOOL
        if tool_name == "search_books":

            allowed_keys = {
                "language",
                "genre",
                "query"
            }

            if not set(arguments).issubset(allowed_keys):
                return {
                    "error": "Invalid search arguments."
                }

            result = search_books(**arguments)

            logger.info(
                "search_books completed. Results: %s",
                len(result)
            )

            return result

        # GET BOOK DETAILS TOOL
        elif tool_name == "get_book_details":

            if set(arguments) != {"book_id"}:
                return {
                    "error": "A valid book_id is required."
                }

            result = get_book_details(
                arguments["book_id"]
            )

            if result is None:
                logger.warning(
                    "Book not found: ID %s",
                    arguments["book_id"]
                )

                return {
                    "error": "Book not found."
                }

            logger.info(
                "get_book_details completed. Book ID: %s",
                arguments["book_id"]
            )

            return result

        # UNKNOWN TOOL
        else:
            logger.warning(
                "Unknown tool requested: %s",
                tool_name
            )

            return {
                "error": "Unknown tool requested."
            }

    except (ValueError, TypeError, KeyError) as error:

        logger.warning(
            "Tool validation error: %s",
            error
        )

        return {
            "error": str(error)
        }

    except Exception:

        logger.exception(
            "Unexpected tool execution error"
        )

        return {
            "error": "Tool execution failed."
        }


# --------------------------------------------------
# AI AGENT
# --------------------------------------------------

def ask_agent(user_message):

    # VALIDATE USER INPUT
    if (
        not isinstance(user_message, str)
        or not user_message.strip()
    ):
        raise ValueError(
            "User message cannot be empty."
        )

    # LOAD API KEY
    load_dotenv(PROJECT_DIR / ".env")

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError(
            "API key not found. Check your .env file."
        )

    # CREATE CLIENT
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        timeout=30.0
    )

    # INITIAL CONVERSATION
    messages = [
        {
            "role": "system",
            "content": (
                "You are BookMatch AI, a helpful multilingual "
                "book recommendation assistant. "

                "You support Kazakh, Russian, and English. "

                "Always respond in the same language as the user. "

                "IMPORTANT SEARCH RULES: "

                "1. Use search_books for book searches. "

                "2. When the user asks what books are available, "
                "such as 'What books do you have?' or "
                "'Қандай кітаптар бар?', call search_books "
                "without filters. Do not search for words like "
                "'bestseller' unless explicitly requested. "

                "3. When the user asks about a topic, search "
                "using relevant keywords and the appropriate genre. "

                "4. For Kazakh queries, understand these topics: "
                "'адамгершілік', 'мейірімділік', 'тәрбие', "
                "'рухани даму', and 'мінез'. "

                "5. For self-development queries, consider "
                "self-development, self-help, personal growth, "
                "habits, and productivity. "

                "6. If the first search returns no results, "
                "you may try another relevant search if you "
                "can include it in the current tool request. "
                "Do not claim that books were found unless "
                "the tool actually returned them. "

                "7. Base all book recommendations only on "
                "actual tool results. Never invent books. "

                "8. For a specific book ID, use get_book_details. "

                "9. For general questions that do not need "
                "catalog information, answer without tools. "

                "10. When the user asks for recommendations "
                "without specifying preferences, ask a short "
                "clarifying question instead of searching "
                "for an invented keyword. "

                "11. If a tool returns an error, explain it "
                "clearly to the user. "

                "12. If a search returns no results, explain "
                "that no matching books were found. "
            )
        },
        {
            "role": "user",
            "content": user_message.strip()
        }
    ]

    try:

        # FIRST LLM REQUEST
        # LLM DECIDES WHETHER TO USE TOOLS

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        if not response.choices:
            raise RuntimeError(
                "AI returned an empty response."
            )

        assistant_message = response.choices[0].message

        # NO TOOL REQUIRED
        if not assistant_message.tool_calls:

            if (
                not assistant_message.content
                or not assistant_message.content.strip()
            ):
                raise RuntimeError(
                    "AI returned an empty response."
                )

            logger.info(
                "AI responded without using a tool"
            )

            return assistant_message

        # SAVE ASSISTANT TOOL REQUEST
        messages.append(
            assistant_message.model_dump(
                exclude_none=True
            )
        )

        # EXECUTE REQUESTED TOOLS
        for index, tool_call in enumerate(
            assistant_message.tool_calls
        ):

            if index >= MAX_TOOL_CALLS:

                logger.warning(
                    "Tool execution limit reached"
                )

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

                except (
                    json.JSONDecodeError,
                    TypeError
                ):

                    logger.warning(
                        "Invalid JSON tool arguments"
                    )

                    tool_result = {
                        "error": "Invalid tool arguments."
                    }

            # RETURN TOOL RESULT TO THE LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(
                    tool_result,
                    ensure_ascii=False
                )
            })

        # SECOND LLM REQUEST
        # GENERATE FINAL ANSWER USING TOOL RESULTS

        final_response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=TOOLS,
            tool_choice="none"
        )

        if not final_response.choices:
            raise RuntimeError(
                "AI returned an empty final response."
            )

        final_message = final_response.choices[0].message

        if (
            not final_message.content
            or not final_message.content.strip()
        ):
            raise RuntimeError(
                "AI generated an empty final answer."
            )

        logger.info(
            "AI generated final response"
        )

        return final_message

    # API ERRORS
    except OpenAIError as error:

        logger.exception(
            "OpenRouter API error"
        )

        raise RuntimeError(
            "AI service is temporarily unavailable. "
            "Check your API connection and try again."
        ) from error

    # EXPECTED AGENT ERRORS
    except RuntimeError:
        raise

    # UNEXPECTED ERRORS
    except Exception as error:

        logger.exception(
            "Unexpected agent error"
        )

        raise RuntimeError(
            "An unexpected error occurred in BookMatch AI."
        ) from error
