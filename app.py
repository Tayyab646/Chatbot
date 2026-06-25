import os
from pathlib import Path

import streamlit as st

from src.data_loader import load_laptop_data
from src.chroma_manager import ChromaManager
from src.reasoning_engine import ReasoningEngine
from src.query_builder import build_user_query
from src.utils import format_price, parse_budget


BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "laptops_50_recommendation_data.csv"
CHROMA_DIR = BASE_DIR / "chroma_db"


st.set_page_config(
    page_title="KRR Laptop Recommendation Chatbot",
    page_icon="💻",
    layout="wide",
)


QUESTIONS = [
    {
        "key": "purpose",
        "question": "What is your main purpose?",
        "type": "select",
        "options": ["Student", "Programming", "Gaming", "AI/ML", "Business", "Video Editing", "General Use"],
    },
    {
        "key": "budget",
        "question": "What is your budget in PKR?",
        "type": "number",
        "min_value": 50000,
        "max_value": 800000,
        "default": 200000,
        "step": 10000,
    },
    {
        "key": "ram_required",
        "question": "How much RAM do you need?",
        "type": "select",
        "options": ["8GB", "16GB", "32GB", "Not sure"],
    },
    {
        "key": "gpu_required",
        "question": "Do you need a dedicated GPU?",
        "type": "select",
        "options": ["Yes", "No", "Not sure"],
    },
    {
        "key": "battery_preference",
        "question": "Is battery life important?",
        "type": "select",
        "options": ["Low", "Medium", "High"],
    },
    {
        "key": "weight_preference",
        "question": "Do you prefer a lightweight laptop?",
        "type": "select",
        "options": ["Yes", "No", "No preference"],
    },
    {
        "key": "brand_preference",
        "question": "Do you have any preferred brand?",
        "type": "select",
        "options": ["HP", "Dell", "Lenovo", "ASUS", "Acer", "Apple", "Any"],
    },
    {
        "key": "screen_preference",
        "question": "What screen size do you prefer?",
        "type": "select",
        "options": ["13-14 inch", "15-16 inch", "Any"],
    },
]


def init_session():
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "question_index" not in st.session_state:
        st.session_state.question_index = 0
    if "finished" not in st.session_state:
        st.session_state.finished = False


def reset_chat():
    st.session_state.answers = {}
    st.session_state.question_index = 0
    st.session_state.finished = False


@st.cache_resource
def get_chroma_manager():
    return ChromaManager(persist_dir=str(CHROMA_DIR))


@st.cache_data
def get_data():
    return load_laptop_data(CSV_PATH)


def display_laptop_card(result, rank=1):
    laptop = result["laptop"]
    meta = laptop["metadata"]

    st.markdown(f"### #{rank} {meta['brand']} {meta['model']}")
    st.markdown(f"**Score:** `{result['score']}`")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write(f"**Category:** {meta['category']}")
        st.write(f"**Processor:** {meta['processor']}")
        st.write(f"**RAM:** {meta['ram_gb']}GB")
        st.write(f"**Storage:** {meta['storage_gb']}GB SSD")

    with col2:
        st.write(f"**GPU:** {meta['gpu']}")
        st.write(f"**GPU Type:** {meta['gpu_type']}")
        st.write(f"**Battery:** {meta['battery_life']}")
        st.write(f"**Weight:** {meta['weight_class']}")

    with col3:
        st.write(f"**Price:** {format_price(meta['price_pkr'])}")
        st.write(f"**Display:** {meta['display_size_inch']} inch")
        st.write(f"**Best For:** {meta['best_for']}")

    st.write(f"**Strengths:** {meta['strengths']}")
    st.write(f"**Limitations:** {meta['limitations']}")

    with st.expander("KRR Reasoning Explanation"):
        st.markdown("#### Rules Satisfied")
        for rule in result["satisfied_rules"]:
            st.success(rule)

        if result["not_satisfied_rules"]:
            st.markdown("#### Rules Not Satisfied")
            for rule in result["not_satisfied_rules"]:
                st.warning(rule)


def build_database_section():
    st.sidebar.header("Database Setup")

    try:
        df = get_data()
        st.sidebar.success(f"CSV loaded: {len(df)} laptops")
    except Exception as e:
        st.sidebar.error(f"CSV error: {e}")
        return None, None

    try:
        chroma = get_chroma_manager()
        count = chroma.count()
        st.sidebar.info(f"ChromaDB records: {count}")

        if count == 0:
            st.sidebar.warning("ChromaDB is empty. Build database first.")

        if st.sidebar.button("Build ChromaDB"):
            result = chroma.build_from_dataframe(df, rebuild=False)
            st.sidebar.success(result["message"])
            st.cache_resource.clear()
            st.rerun()

        if st.sidebar.button("Rebuild ChromaDB"):
            result = chroma.build_from_dataframe(df, rebuild=True)
            st.sidebar.success(result["message"])
            st.cache_resource.clear()
            st.rerun()

        return df, chroma

    except Exception as e:
        st.sidebar.error(f"ChromaDB error: {e}")
        return df, None


def main():
    init_session()

    st.title("💻 Laptop Recommendation Chatbot")
    st.caption("Knowledge Representation and Reasoning + RAG using ChromaDB and Sentence Transformer")

    df, chroma = build_database_section()

    with st.sidebar:
        st.header("Chat Controls")
        if st.button("Reset Chat"):
            reset_chat()
            st.rerun()

        st.header("Current Facts")
        if st.session_state.answers:
            st.json(st.session_state.answers)
        else:
            st.write("No facts collected yet.")

    if df is None or chroma is None:
        st.error("Please fix CSV or ChromaDB setup first.")
        return

    if chroma.count() == 0:
        st.warning("Please click **Build ChromaDB** in the sidebar before using the chatbot.")
        return

    st.markdown(
        """
        This chatbot asks questions one by one, stores your answers as facts,
        retrieves relevant laptops from ChromaDB, and applies forward chaining rules
        for final recommendation.
        """
    )

    # Show previous Q/A as chat messages
    for i, q in enumerate(QUESTIONS):
        key = q["key"]
        if key in st.session_state.answers:
            with st.chat_message("assistant"):
                st.write(q["question"])
            with st.chat_message("user"):
                st.write(st.session_state.answers[key])

    if not st.session_state.finished:
        idx = st.session_state.question_index

        if idx < len(QUESTIONS):
            q = QUESTIONS[idx]

            with st.chat_message("assistant"):
                st.write(q["question"])

            with st.form(f"question_form_{idx}", clear_on_submit=False):
                if q["type"] == "select":
                    answer = st.selectbox("Choose one:", q["options"], key=f"input_{q['key']}")
                elif q["type"] == "number":
                    answer = st.number_input(
                        "Enter amount:",
                        min_value=q["min_value"],
                        max_value=q["max_value"],
                        value=q["default"],
                        step=q["step"],
                        key=f"input_{q['key']}",
                    )
                else:
                    answer = st.text_input("Your answer:", key=f"input_{q['key']}")

                submitted = st.form_submit_button("Submit Answer")

            if submitted:
                st.session_state.answers[q["key"]] = answer
                st.session_state.question_index += 1

                if st.session_state.question_index >= len(QUESTIONS):
                    st.session_state.finished = True

                st.rerun()

    if st.session_state.finished:
        st.divider()
        st.header("Final Recommendation")

        reasoning = ReasoningEngine()
        user_facts = reasoning.convert_user_answers_to_facts(st.session_state.answers)

        st.subheader("Collected User Facts")
        st.json(user_facts)

        query = build_user_query(user_facts)

        st.subheader("RAG Query Built from Facts")
        st.info(query)

        with st.spinner("Searching ChromaDB and applying KRR reasoning rules..."):
            retrieved = chroma.search(query, n_results=15)
            ranked = reasoning.recommend(retrieved, user_facts)

        if not ranked:
            st.error("No laptop records were retrieved. Please rebuild ChromaDB.")
            return

        best = ranked[0]
        st.success(
            f"Best Recommendation: {best['laptop']['metadata']['brand']} {best['laptop']['metadata']['model']}"
        )

        display_laptop_card(best, rank=1)

        st.divider()
        st.header("Top 3 Alternative Laptops")

        alternatives = ranked[1:4]
        for i, alt in enumerate(alternatives, start=2):
            with st.expander(f"#{i} {alt['laptop']['metadata']['brand']} {alt['laptop']['metadata']['model']} | Score: {alt['score']}"):
                display_laptop_card(alt, rank=i)

        st.divider()
        st.header("Why this is a KRR Project")
        st.markdown(
            """
            - User answers are stored as **facts**.
            - Laptop specifications are treated as **knowledge facts**.
            - IF-THEN rules are applied using **forward chaining**.
            - ChromaDB performs **RAG-style retrieval**.
            - Final decision is made by the **reasoning engine**, not by an LLM.
            """
        )


if __name__ == "__main__":
    main()
