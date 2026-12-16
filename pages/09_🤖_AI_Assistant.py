
import os
import re
import streamlit as st
from dotenv import load_dotenv
from services.history_service import HistoryService

from assistant import (
    AssistantEngine,
    AssistantConfigurationError,
    AssistantProviderError,
    create_provider,
)


# --------------------------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Assistant | ECS",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

def initialize_chat():

    defaults = {
        "assistant_messages": [],
        "assistant_engine": None,
        "assistant_error": None,
        "assistant_provider_name": os.getenv(
            "AI_PROVIDER", "groq"
        ).strip().upper(),
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


initialize_chat()

# --------------------------------------------------
# MATHEMATICAL RESPONSE RENDERER
# --------------------------------------------------

def render_assistant_response(response: str):
    r"""
    Render AI-generated Markdown and LaTeX
    using Streamlit's native Markdown renderer.
    """

    if not response:
        return

    response = response.replace("\r\n", "\n").strip()

    # Remove unnecessary display commands.
    response = response.replace(
        r"\displaystyle",
        "",
    )

    # Fix common malformed derivative notation.
    response = re.sub(
        r"(\\frac\{d\}\{dx\})\s*,\s*",
        r"\1",
        response,
    )

    response = re.sub(
        r"(\\frac\{dy\}\{dx\})\s*,\s*",
        r"\1",
        response,
    )

    # Render Markdown and LaTeX together.
    st.markdown(
        response,
        unsafe_allow_html=False,
    )

# --------------------------------------------------
# INITIALIZE AI ENGINE
# --------------------------------------------------

def initialize_engine():

    if st.session_state.assistant_engine is not None:
        return True

    try:

        provider = create_provider()

        st.session_state.assistant_engine = AssistantEngine(
            provider
        )

        st.session_state.assistant_provider_name = (
            os.getenv("AI_PROVIDER", "groq").strip().upper()
        )

        st.session_state.assistant_error = None

        return True

    except (
        AssistantConfigurationError,
        AssistantProviderError,
    ) as exc:

        st.session_state.assistant_error = str(exc)

        return False


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🤖 AI Assistant")

st.caption(
    "Your intelligent mathematics, science, "
    "engineering and programming assistant."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.subheader("Assistant Settings")

    st.caption(
        f"Provider: {st.session_state.assistant_provider_name}"
    )

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True,
    ):

        st.session_state.assistant_messages = []

        st.rerun()

    st.divider()

    st.subheader("Capabilities")

    st.markdown(
        r"""
        - Mathematics
        - Physics
        - Chemistry
        - Engineering
        - Programming
        - Scientific calculations
        - Technical explanations
        """
    )

    st.divider()

    st.info(
        "The assistant uses an external AI API. "
        "Avoid submitting sensitive or confidential information."
    )


# --------------------------------------------------
# PROVIDER INITIALIZATION
# --------------------------------------------------

if not initialize_engine():

    st.error(
        "Unable to initialize the AI Assistant."
    )

    st.warning(
        st.session_state.assistant_error
    )

    st.info(
        "Check your API key and provider configuration "
        "in your .env file."
    )

    st.stop()


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.assistant_messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":

            render_assistant_response(
                message["content"]
            )

        else:

            st.markdown(
                message["content"],
                unsafe_allow_html=False,
            )


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

user_input = st.chat_input(
    "Ask anything about mathematics, science or engineering..."
)


# --------------------------------------------------
# GENERATE AI RESPONSE
# --------------------------------------------------

if user_input:

    # Save user message

    st.session_state.assistant_messages.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    with st.chat_message("user"):

        st.markdown(user_input)

    # Generate response

    with st.chat_message("assistant"):

        with st.spinner("ECS AI is thinking..."):

            try:

                # Previous conversation history

                history = (
                    st.session_state.assistant_messages[:-1]
                )

                # Generate AI response

                response = (
                    st.session_state.assistant_engine.chat(
                        user_input,
                        history,
                    )
                )

                if not response or not response.strip():

                    raise AssistantProviderError(
                        "The AI provider returned an empty response."
                    )

                # Preserve original response

                original_response = response.strip()

                # Render corrected mathematical formatting

                render_assistant_response(
                    original_response
                )
                
                # Save successful AI interaction

                HistoryService.save(
                    user_input,
                    original_response,
                    source="AI Assistant",
                )
                
                # Save original response

                st.session_state.assistant_messages.append(
                    {
                        "role": "assistant",
                        "content": original_response,
                    }
                )

            except (
                AssistantProviderError,
                AssistantConfigurationError,
            ) as exc:

                st.session_state.assistant_messages.pop()

                st.error(str(exc))

            except Exception:

                st.session_state.assistant_messages.pop()

                st.error(
                    "An unexpected error occurred. "
                    "Please try again."
                )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Engineering Calculator Suite (ECS) | AI Assistant"
)
