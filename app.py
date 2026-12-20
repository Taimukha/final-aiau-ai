
import streamlit as st

from src.book_tools import search_books
from src.agent import ask_agent


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="BookMatch AI",
    page_icon="📚",
    layout="wide"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F6F0;
    color: #303A32;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(
        110deg,
        #E9E8D9 0%,
        #F2F0E5 55%,
        #DCE5D9 100%
    );
    border: 1px solid #E0E3D7;
    border-radius: 22px;
    padding: 38px 42px;
    margin-bottom: 28px;
}

.hero h1 {
    color: #244B3B !important;
    font-family: Georgia, serif;
    font-size: 42px;
    margin-bottom: 10px;
}

.hero p {
    color: #58665A;
    font-size: 16px;
    max-width: 580px;
}

.hero-label {
    display: inline-block;
    background: #244B3B;
    color: white;
    padding: 9px 17px;
    border-radius: 10px;
    font-size: 13px;
    margin-top: 8px;
}

h1, h2, h3 {
    color: #294B3C !important;
}

h2 {
    font-family: Georgia, serif;
}

.stButton > button {
    background-color: #244B3B;
    color: #FFFFFF;
    border: 1px solid #244B3B;
    border-radius: 11px;
    font-weight: 600;
    min-height: 42px;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #37634F;
    color: white;
    border-color: #37634F;
}

div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border-radius: 10px;
    border-color: #DCE2D7;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFEFA;
    border: 1px solid #E6E7DD;
    border-radius: 15px;
}

.book-placeholder {
    height: 110px;
    background: linear-gradient(
        135deg,
        #E8E8D9,
        #D3DDCE
    );
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 42px;
    margin-bottom: 12px;
}

.chat-intro {
    background-color: #E3EADD;
    padding: 15px;
    border-radius: 13px;
    color: #334D3C;
    margin-bottom: 14px;
}

div[data-testid="stChatInput"] {
    border: 1px solid #D9E0D6;
    border-radius: 13px;
}

div[data-testid="stChatMessage"] {
    background-color: #FFFFFF;
    border: 1px solid #E8EAE2;
    border-radius: 13px;
    padding: 12px;
    margin-bottom: 10px;
}

div[data-testid="stExpander"] {
    border: 1px solid #E1E6DC;
    border-radius: 11px;
    background: #FAFBF7;
}

hr {
    border-color: #E2E5DC;
}

</style>
""", unsafe_allow_html=True)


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

st.markdown("""
<div class="hero">

    <h1>BookMatch AI ✦</h1>

    <p>
        Discover your next favorite book with the help of AI.
        Find books that match your interests, language and reading goals.
    </p>

    <div class="hero-label">
        Explore Books &nbsp; →
    </div>

</div>
""", unsafe_allow_html=True)


# ==================================================
# MAIN TWO-COLUMN LAYOUT
# ==================================================

left_column, right_column = st.columns(
    [1.45, 0.95],
    gap="large"
)


# ==================================================
# LEFT SIDE - BOOK SEARCH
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

    # ==============================================
    # SEARCH LOGIC
    # ==============================================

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

            except Exception as error:

                st.error(
                    "Something went wrong while searching."
                )

                st.caption(str(error))

    # ==============================================
    # BOOK RESULTS
    # ==============================================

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

                            # Book placeholder without images

                            st.markdown("""
                            <div class="book-placeholder">
                                📚
                            </div>
                            """, unsafe_allow_html=True)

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

                            with st.expander(
                                "📖 View Details"
                            ):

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
                                    f"**Topics:** "
                                    f"{', '.join(book['topics'])}"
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
# RIGHT SIDE - AI CHAT
# ==================================================

with right_column:

    st.header("🤖 Chat with BookMatch AI")

    st.caption(
        "Ask me about books, reading, motivation "
        "or personal development."
    )

    st.markdown("""
    <div class="chat-intro">

        <b>👋 Hello!</b><br><br>

        How can I help you today? Whether you're looking
        for a book recommendation, need details on a
        specific title, or have questions about our catalog,
        just let me know.

    </div>
    """, unsafe_allow_html=True)

    # ==============================================
    # QUICK PROMPTS
    # ==============================================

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

    # ==============================================
    # CHAT HISTORY
    # ==============================================

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # ==============================================
    # CHAT INPUT
    # ==============================================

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

        # ==========================================
        # AI RESPONSE
        # ==========================================

        with st.chat_message("assistant"):

            with st.spinner("BookMatch AI is thinking..."):

                try:

                    answer = ask_agent(prompt_to_process)

                    answer_text = (
                        answer.content
                        if answer.content
                        else "Sorry, I couldn't generate an answer."
                    )

                    st.markdown(answer_text)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer_text
                    })

                except Exception as error:

                    error_message = (
                        "Sorry, something went wrong "
                        "while connecting to AI."
                    )

                    st.error(error_message)

                    st.caption(
                        f"Technical details: {error}"
                    )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })

    # ==============================================
    # CLEAR CHAT
    # ==============================================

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

st.markdown("""
<div style="
    text-align:center;
    color:#899185;
    padding:12px;
    font-size:13px;
">
    📚 BookMatch AI · Find your next favorite book
</div>
""", unsafe_allow_html=True)
