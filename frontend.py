"""
Streamlit UI for the Text-to-SQL Agent
"""

import streamlit as st
import pandas as pd
from backend import TextToSQLAgent

# ---------- Page Config ----------
st.set_page_config(
    page_title="Text-to-SQL Agent",
    page_icon="🗄️",
    layout="wide"
)

# ---------- Session State ----------
if "agent" not in st.session_state:
    st.session_state.agent = None

if "connected" not in st.session_state:
    st.session_state.connected = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- Custom Styling ----------
st.markdown("""
<style>
    .stApp {
        background-color: #fafafa;
    }

    .main-header {
        background: linear-gradient(
            90deg,
            #667eea 0%,
            #764ba2 100%
        );
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("""
<div class="main-header">
    <h1>🗄️ Text-to-SQL Agent</h1>
    <p>
        Ask questions in plain English and get
        answers from your database.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:

    st.markdown("## 🔌 Database Connection")

    db_type = st.selectbox(
        "Database Type",
        ["MySQL", "PostgreSQL", "SQLite"]
    )

    host = st.text_input(
        "Host",
        value="localhost"
    )

    port = st.text_input(
        "Port",
        value="3306"
    )

    user = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    database = st.text_input(
        "Database Name / SQLite File"
    )

    if st.button(
        "🔗 Connect Database",
        use_container_width=True
    ):

        try:

            st.session_state.agent = TextToSQLAgent(
                db_type=db_type,
                host=host,
                port=port,
                user=user,
                password=password,
                database=database
            )

            st.session_state.connected = True

            st.success(
                "✅ Connected successfully!"
            )

        except Exception as e:

            st.session_state.connected = False

            st.error(
                f"❌ Connection failed:\n{e}"
            )

    st.markdown("---")

    if st.session_state.connected:

        agent = st.session_state.agent

        st.success(
            f"Connected to {db_type}"
        )

        st.markdown("### 📋 Available Tables")

        try:
            for table in agent.get_table_names():
                st.markdown(
                    f"- `{table}`"
                )
        except Exception:
            st.warning(
                "Unable to load tables."
            )

        try:
            with st.expander(
                "📐 View Schema"
            ):
                st.code(
                    agent.get_schema_info(),
                    language="sql"
                )
        except Exception:
            pass

    st.markdown("### 💡 Sample Questions")

    samples = [
        "How many students are enrolled in GenAI?",
        "Which student got the highest placement package?",
        "List all students from Bangalore",
        "What is the average package by course?",
        "Show total revenue from each course"
    ]

    for q in samples:

        if st.button(
            q,
            key=f"sample_{q}",
            use_container_width=True
        ):
            st.session_state.pending_question = q
            st.rerun()

    st.markdown("---")

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

# ---------- Require Connection ----------
if not st.session_state.connected:

    st.info(
        "👈 Connect to a database from the sidebar to begin."
    )

    st.stop()

agent = st.session_state.agent

# ---------- Helper Function ----------
def try_parse_to_df(raw_result):

    try:

        data = eval(raw_result)

        if (
            isinstance(data, list)
            and len(data) > 0
            and isinstance(data[0], tuple)
        ):
            return pd.DataFrame(data)

    except Exception:
        pass

    return None

# ---------- Chat History ----------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if msg["role"] == "user":

            st.markdown(
                msg["content"]
            )

        else:

            st.markdown(
                msg["content"]["answer"]
            )

            with st.expander(
                "📘 Query Explanation"
            ):
                st.write(
                    msg["content"].get(
                        "sql_explanation",
                        ""
                    )
                )

            with st.expander(
                "🔍 View SQL Query"
            ):
                st.code(
                    msg["content"].get(
                        "sql_query",
                        ""
                    ),
                    language="sql"
                )

            df = try_parse_to_df(
                msg["content"].get(
                    "raw_result",
                    ""
                )
            )

            if df is not None and not df.empty:

                with st.expander(
                    "📊 View Result Data"
                ):
                    st.dataframe(
                        df,
                        use_container_width=True
                    )

            else:

                with st.expander(
                    "📄 Raw Result"
                ):
                    st.text(
                        msg["content"].get(
                            "raw_result",
                            ""
                        )
                    )

# ---------- Question Input ----------
question = None

if "pending_question" in st.session_state:

    question = st.session_state.pending_question

    del st.session_state.pending_question

user_input = st.chat_input(
    "Ask a question about your database..."
)

if user_input:
    question = user_input

# ---------- Process Question ----------
if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "🤔 Generating SQL and querying database..."
        ):

            try:

                result = agent.query(question)

                st.markdown(
                    result["answer"]
                )

                with st.expander(
                    "📘 Query Explanation"
                ):
                    st.write(
                        result.get(
                            "sql_explanation",
                            ""
                        )
                    )

                with st.expander(
                    "🔍 View SQL Query"
                ):
                    st.code(
                        result.get(
                            "sql_query",
                            ""
                        ),
                        language="sql"
                    )

                df = try_parse_to_df(
                    result.get(
                        "raw_result",
                        ""
                    )
                )

                if (
                    df is not None
                    and not df.empty
                ):

                    with st.expander(
                        "📊 View Result Data"
                    ):
                        st.dataframe(
                            df,
                            use_container_width=True
                        )

                else:

                    with st.expander(
                        "📄 Raw Result"
                    ):
                        st.text(
                            result.get(
                                "raw_result",
                                ""
                            )
                        )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result
                })

            except Exception as e:

                error_msg = f"❌ Error: {e}"

                st.error(error_msg)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": {
                        "answer": error_msg,
                        "sql_query": "",
                        "sql_explanation": "",
                        "raw_result": ""
                    }
                })

# ---------- Footer ----------
st.markdown("---")

st.markdown(
    """
    <p style='text-align:center;color:#888;'>
    Built with LangGraph + Streamlit +
    MySQL + PostgreSQL + SQLite
    </p>
    """,
    unsafe_allow_html=True
)