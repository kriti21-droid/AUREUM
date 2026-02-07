import streamlit as st
from llm import call_llm, score_answer
from prompts import SYSTEM_PROMPT
from report import generate_report

# ---------- Page Config ----------
st.set_page_config(
    page_title="Behavioral Interview Simulator",
    layout="centered"
)

# ---------- Constants ----------
MAX_QUESTIONS = 5

# ---------- Session State ----------
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

if "started" not in st.session_state:
    st.session_state.started = False

if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "scores" not in st.session_state:
    st.session_state.scores = []

if "interview_done" not in st.session_state:
    st.session_state.interview_done = False


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("Interview Simulator")
    st.write(
        """
        This simulates a **real behavioral interview**.
        
        • You’ll be asked **5 questions**  
        • Answer honestly & clearly  
        • You’ll receive a **performance report** at the end  
        """
    )

    if st.session_state.started:
        st.markdown("#### Progress")
        st.progress(st.session_state.question_count / MAX_QUESTIONS)
        st.write(
            f"Question **{st.session_state.question_count} / {MAX_QUESTIONS}**"
        )


# ---------- Title ----------
st.markdown(
    "<h1 style='text-align: center;'>Behavioral Interview Simulator</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center; color: grey;'>Practice. Reflect. Improve.</p>",
    unsafe_allow_html=True
)
st.divider()


# ---------- Start Interview ----------
if not st.session_state.started:
    st.markdown("### Ready to begin?")
    st.write("Click below when you're ready to start your interview.")

    if st.button("Start Interview", use_container_width=True):
        st.session_state.started = True
        first_question = call_llm(st.session_state.messages)
        st.session_state.messages.append(
            {"role": "assistant", "content": first_question}
        )
        st.session_state.question_count += 1
        st.rerun()


# ---------- Display Conversation ----------
for msg in st.session_state.messages:
    if msg["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown("**Interviewer**")
            st.write(msg["content"])

    elif msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown("**You**")
            st.write(msg["content"])


# ---------- Candidate Answer ----------
if st.session_state.started and not st.session_state.interview_done:
    st.divider()
    st.markdown("Your Answer")

    answer = st.text_area(
        "Type your response here",
        height=150,
        placeholder="Structure your answer using STAR method..."
    )

    col1, col2 = st.columns([3, 1])

    with col2:
        submit = st.button("Submit ➜", use_container_width=True)

    if submit:
        if not answer.strip():
            st.warning("Please enter a meaningful answer.")
            st.stop()

        # Save answer
        st.session_state.messages.append(
            {"role": "user", "content": answer}
        )

        # Score answer
        with st.spinner("Evaluating your response..."):
            score = score_answer(answer)
            st.session_state.scores.append(score)

        # Next question or end
        if st.session_state.question_count < MAX_QUESTIONS:
            response = call_llm(st.session_state.messages)
            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )
            st.session_state.question_count += 1
        else:
            st.session_state.interview_done = True

        st.rerun()


# ---------- Interview Completed ----------
if st.session_state.interview_done:
    st.divider()
    st.success("Interview Completed!")

    st.markdown("Performance Report")

    report = generate_report(st.session_state.scores)
    st.json(report)

    st.markdown(
        """
        ### What you can do next
        • Review weak areas  
        • Practice concise storytelling  
        • Retry the interview for improvement  
        """
    )

    if st.button("Restart Interview"):
        st.session_state.clear()
        st.rerun()
