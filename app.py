
import re
import streamlit as st

from src.book_tools import search_books
from src.agent import ask_agent


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="BookMatch AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==================================================
# CUSTOM CSS — CREAM & FOREST GREEN THEME
# ==================================================

st.markdown(
"""<style>

/* COLORS */
:root {
    --background: #F7F6F0;
    --white: #FFFEFA;
    --green: #244B3B;
    --green-dark: #193A2D;
    --green-hover: #37634F;
    --heading: #294B3C;
    --text: #303A32;
    --muted: #58665A;
    --light-green: #E3EADD;
    --border: #E1E5DA;
}

/* APP BACKGROUND */
.stApp {
    background-color: var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1450px;
    padding-top: 1.6rem;
    padding-bottom: 3rem;
}

/* TEXT */
.stApp p,
.stApp label,
.stApp li,
.stApp [data-testid="stCaptionContainer"] {
    color: var(--text);
}

h1, h2, h3, h4 {
    color: var(--heading) !important;
}

h2, h3 {
    font-family: Georgia, serif;
}

/* HERO HEADER */
.hero {
    background: linear-gradient(
        115deg,
        #E9E8D9 0%,
        #F2F0E5 55%,
        #DCE5D9 100%
    );
    border: 1px solid #DDE2D5;
    border-radius: 24px;
    padding: 38px 42px;
    margin-bottom: 28px;
    box-shadow: 0 8px 24px rgba(36, 75, 59, 0.06);
}

.hero h1 {
    color: #244B3B !important;
    font-family: Georgia, serif;
    font-size: 42px;
    margin-bottom: 10px;
}

.hero p {
    color: #45574A !important;
    font-size: 16px;
    max-width: 620px;
    line-height: 1.6;
}

.hero-label {
    display: inline-block;
    background: #244B3B;
    color: #FFFFFF !important;
    padding: 9px 17px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 600;
    margin-top: 8px;
}

/* BUTTONS */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #244B3B !important;
    color: #FFFFFF !important;
    border: 1px solid #244B3B !important;
    border-radius: 11px !important;
    font-weight: 600 !important;
    min-height: 42px;
    transition: 0.2s ease;
    opacity: 1 !important;
}

.stButton > button *,
.stFormSubmitButton > button * {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #37634F !important;
    border-color: #37634F !important;
    color: #FFFFFF !important;
}

.stButton > button:focus,
.stFormSubmitButton > button:focus {
    box-shadow: 0 0 0 0.2rem rgba(36, 75, 59, 0.2);
}

/* SELECTBOX */
div[data-baseweb="select"] > div {
    background-color: #FFFEFA !important;
    border: 1px solid #DDE2D5 !important;
    border-radius: 11px !important;
}

div[data-baseweb="select"] * {
    color: #303A32 !important;
}

div[data-baseweb="select"] input {
    color: #303A32 !important;
    -webkit-text-fill-color: #303A32 !important;
    caret-color: #244B3B !important;
}

/* DROPDOWN */
div[data-baseweb="popover"] {
    background-color: #FFFEFA !important;
    border: 1px solid #DDE2D5 !important;
    border-radius: 11px !important;
    box-shadow: 0 8px 24px rgba(36, 75, 59, 0.12) !important;
}

div[data-baseweb="popover"] ul {
    background-color: #FFFEFA !important;
}

div[data-baseweb="popover"] li {
    background-color: #FFFEFA !important;
    color: #303A32 !important;
}

div[data-baseweb="popover"] li * {
    color: #303A32 !important;
}

div[data-baseweb="popover"] li:hover {
    background-color: #E3EADD !important;
}

/* BOOK CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFEFA;
    border: 1px solid #E1E5DA;
    border-radius: 16px;
}

.book-placeholder {
    height: 115px;
    background: linear-gradient(
        135deg,
        #E9E8D9,
        #DCE5D9
    );
    border: 1px solid #E1E5DA;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 43px;
    margin-bottom: 12px;
}

/* CHAT INTRO */
.chat-intro {
    background-color: #E3EADD;
    border: 1px solid #D5DFD0;
    padding: 24px;
    border-radius: 18px;
    color: #303A32 !important;
    line-height: 1.7;
    font-size: 16px;
    margin-bottom: 14px;
    font-family: Arial, sans-serif;
}

.chat-intro b {
    color: #244B3B !important;
    font-size: 19px;
}

.chat-intro p {
    color: #303A32 !important;
    margin-top: 12px;
    margin-bottom: 0;
}

/* CHAT INPUT */
.stApp [data-testid="stChatInput"],
.stApp [data-testid="stChatInput"] > div,
.stApp [data-testid="stChatInput"] [data-baseweb="textarea"] {
    background: #FFFEFA !important;
    background-color: #FFFEFA !important;
    border: 1px solid #DDE2D5 !important;
    border-radius: 20px !important;
}

.stApp [data-testid="stChatInput"] textarea,
.stApp [data-testid="stChatInput"] textarea:focus,
.stApp [data-testid="stChatInput"] textarea:hover {
    background: #FFFEFA !important;
    background-color: #FFFEFA !important;
    color: #303A32 !important;
    -webkit-text-fill-color: #303A32 !important;
    caret-color: #244B3B !important;
    font-size: 16px !important;
    opacity: 1 !important;
}

.stApp [data-testid="stChatInput"] textarea::placeholder {
    color: #788478 !important;
    -webkit-text-fill-color: #788478 !important;
    opacity: 1 !important;
}

.stApp [data-testid="stChatInput"] button {
    background: transparent !important;
    color: #244B3B !important;
    opacity: 1 !important;
}

.stApp [data-testid="stChatInput"] button svg {
    fill: #244B3B !important;
    color: #244B3B !important;
}

/* CHAT MESSAGES */
div[data-testid="stChatMessage"] {
    background-color: #FFFEFA !important;
    border: 1px solid #E1E5DA !important;
    border-radius: 14px !important;
    padding: 12px;
    margin-bottom: 10px;
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li {
    color: #303A32 !important;
    font-family: Arial, sans-serif !important;
    font-size: 16px !important;
    line-height: 1.6;
}

div[data-testid="stChatMessage"] strong,
div[data-testid="stChatMessage"] b {
    color: #244B3B !important;
}

/* EXPANDER */
div[data-testid="stExpander"] {
    border: 1px solid #DDE2D5;
    border-radius: 11px;
    background-color: #FAFBF6;
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* DIVIDERS */
hr {
    border-color: #E1E5DA;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #58665A;
    padding: 12px;
    font-size: 13px;
}

/* MOBILE */
@media (max-width: 768px) {
    .hero {
        padding: 26px 22px;
    }

    .hero h1 {
        font-size: 32px;
    }
}

</style>""",
    unsafe_allow_html=True
)


# ==================================================
# HELPER — FORMAT AI RESPONSE
# ==================================================

def format_ai_response(text):

    if not isinstance(text, str):
        return "Sorry, I couldn't generate an answer."

    # Convert HTML line breaks
    text = re.sub(
        r"<br\s*/?>",
        "\n",
        text,
        flags=re.IGNORECASE
    )

    # Convert bold tags
    text = re.sub(
        r"<\s*b\s*>|<\s*strong\s*>",
        "**",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r"<\s*/\s*b\s*>|<\s*/\s*strong\s*>",
        "**",
        text,
        flags=re.IGNORECASE
    )

    # Convert italic tags
    text = re.sub(
        r"<\s*i\s*>|<\s*em\s*>",
        "*",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r"<\s*/\s*i\s*>|<\s*/\s*em\s*>",
        "*",
        text,
        flags=re.IGNORECASE
    )

    return text.strip()


# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "search_results" not in st.session_state:
    st.session_state.search_results = None

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ==================================================
# HERO HEADER
# ==================================================

st.markdown(
"""<div class="hero">
    <h1>BookMatch AI ✦</h1>

    <p>
        Discover your next favorite book with the help of AI.
        Find books that match your interests, language and reading goals.
    </p>

    <div class="hero-label">
        Explore Books &nbsp; →
    </div>
</div>""",
    unsafe_allow_html=True
)


# ==================================================
# MAIN TWO-COLUMN LAYOUT
# ==================================================

left_column, right_column = st.columns(
    [1.45, 0.95],
    gap="large"
)


# ==================================================
# LEFT SIDE — BOOK SEARCH
# ==================================================

with left_column:

    st.header("🔍 Find Books")

    st.caption(
        "Choose your preferences to find a suitable book."
    )

    with st.form("book_search_form"):

        language = st.selectbox(
            "🌐 Language",
            ["Kazakh", "Russian", "English"]
        )

        genre = st.selectbox(
            "⭐ Favorite Genre",
            [
                "All genres",
                "Psychology & Self-development",
                "Fiction",
                "Adventure & Fantasy",
                "Mystery & Detective"
            ]
        )

        submitted = st.form_submit_button(
            "🔎 Find Books",
            use_container_width=True
        )

    # SEARCH LOGIC
    if submitted:

        selected_genre = (
            None if genre == "All genres" else genre
        )

        with st.spinner("Finding suitable books..."):

            try:

                results = search_books(
                    language=language,
                    genre=selected_genre
                )

                st.session_state.search_results = results

            except Exception:

                st.session_state.search_results = None

                st.error(
                    "Something went wrong while searching. Please try again."
                )

    # BOOK RESULTS
    books = st.session_state.search_results

    if books is not None:

        st.divider()

        if books:

            st.subheader(
                f"📚 Books found: {len(books)}"
            )

            for start in range(0, len(books), 2):

                card_columns = st.columns(2)

                for card_column, book in zip(
                    card_columns,
                    books[start:start + 2]
                ):

                    with card_column:

                        with st.container(border=True):

                            st.markdown(
"""<div class="book-placeholder">📚</div>""",
                                unsafe_allow_html=True
                            )

                            st.markdown(
                                f"### {book['title']}"
                            )

                            st.caption(
                                f"✍️ {book['author']}"
                            )

                            st.markdown(
                                f"⭐ **{book['genre']}**"
                            )

                            st.caption(
                                f"Difficulty: {book['difficulty']}"
                            )

                            with st.expander("📖 View Details"):

                                st.write(
                                    f"**Book ID:** {book['id']}"
                                )

                                st.write(
                                    f"**Language:** {book['language']}"
                                )

                                st.write(
                                    f"**Author:** {book['author']}"
                                )

                                st.write("**Description:**")

                                st.write(
                                    book["description"]
                                )

                                st.write(
                                    f"**Topics:** {', '.join(book['topics'])}"
                                )

        else:

            st.info(
                "No books found. Try different preferences."
            )

    else:

        st.info(
            "Choose your language and favorite genre, "
            "then click Find Books."
        )


# ==================================================
# RIGHT SIDE — AI CHAT
# ==================================================

with right_column:

    st.header("🤖 Chat with BookMatch AI")

    st.caption(
        "Ask me about books, reading, motivation "
        "or personal development."
    )

    # CHAT INTRO
    st.markdown(
"""<div class="chat-intro">
    <b>👋 Hello!</b>

    <p>
        How can I help you today? Whether you're looking
        for a book recommendation, need details on a
        specific title, or have questions about our catalog,
        just let me know.
    </p>
</div>""",
        unsafe_allow_html=True
    )

    # QUICK PROMPTS
    st.caption("✨ Try asking")

    prompt_col1, prompt_col2 = st.columns(2)

    with prompt_col1:

        if st.button(
            "Recommend a book",
            use_container_width=True
        ):

            st.session_state.pending_prompt = (
                "Recommend a book for me."
            )

        if st.button(
            "Books in English",
            use_container_width=True
        ):

            st.session_state.pending_prompt = (
                "Find books in English."
            )

    with prompt_col2:

        if st.button(
            "Find books by genre",
            use_container_width=True
        ):

            st.session_state.pending_prompt = (
                "Show me books by genre."
            )

        if st.button(
            "Self-development",
            use_container_width=True
        ):

            st.session_state.pending_prompt = (
                "Find books about self-development."
            )

    st.divider()

    # CHAT HISTORY
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            formatted_message = format_ai_response(
                message["content"]
            )

            st.markdown(formatted_message)

    # CHAT INPUT
    user_prompt = st.chat_input(
        "Type your message..."
    )

    prompt_to_process = (
        st.session_state.pending_prompt
        or user_prompt
    )

    if prompt_to_process:

        st.session_state.pending_prompt = None

        st.session_state.messages.append({
            "role": "user",
            "content": prompt_to_process
        })

        with st.chat_message("user"):

            st.markdown(prompt_to_process)

        # AI RESPONSE
        with st.chat_message("assistant"):

            with st.spinner("BookMatch AI is thinking..."):

                try:

                    answer = ask_agent(prompt_to_process)

                    answer_text = (
                        answer.content
                        if getattr(answer, "content", None)
                        else "Sorry, I couldn't generate an answer. Please try again."
                    )

                    answer_text = format_ai_response(
                        answer_text
                    )

                    st.markdown(answer_text)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer_text
                    })

                except Exception:

                    error_message = (
                        "Sorry, something went wrong while connecting to AI. "
                        "Please check the API configuration and try again."
                    )

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })

    # CLEAR CHAT
    if st.session_state.messages:

        if st.button(
            "🗑️ Clear Chat",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.session_state.pending_prompt = None

            st.rerun()


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
"""<div class="footer">
    📚 BookMatch AI · Find your next favorite book
</div>""",
    unsafe_allow_html=True
)
