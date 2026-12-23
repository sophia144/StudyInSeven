import streamlit as st

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="StudyInSeven",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudyInSeven")
st.subheader("Your personalised A-level revision assistant")

st.write(
    "Revise smarter with short quizzes tailored "
    "to your understanding."
)

st.divider()


# ---------------------------------
# SAMPLE QUESTIONS
# ---------------------------------

questions = [
    {
        "question": "What is the function of mitochondria?",
        "options": [
            "Protein synthesis",
            "ATP production",
            "Photosynthesis",
            "DNA replication"
        ],
        "answer": "ATP production",
        "explanation": (
            "Mitochondria are the site of aerobic respiration, "
            "which produces ATP."
        )
    },
    {
        "question": "Which organelle contains genetic material?",
        "options": [
            "Ribosome",
            "Golgi apparatus",
            "Nucleus",
            "Lysosome"
        ],
        "answer": "Nucleus",
        "explanation": (
            "The nucleus contains most of the cell's DNA."
        )
    },
    {
        "question": "What is the function of ribosomes?",
        "options": [
            "Protein synthesis",
            "Lipid storage",
            "ATP production",
            "Cell division"
        ],
        "answer": "Protein synthesis",
        "explanation": (
            "Ribosomes translate mRNA to produce proteins."
        )
    },
    {
        "question": "Which structure controls movement into and out of cells?",
        "options": [
            "Cell wall",
            "Cell membrane",
            "Nucleus",
            "Cytoplasm"
        ],
        "answer": "Cell membrane",
        "explanation": (
            "The cell membrane is selectively permeable "
            "and regulates movement of substances."
        )
    },
    {
        "question": "What is the main function of the Golgi apparatus?",
        "options": [
            "DNA replication",
            "ATP production",
            "Modifying and packaging proteins",
            "Photosynthesis"
        ],
        "answer": "Modifying and packaging proteins",
        "explanation": (
            "The Golgi apparatus modifies and packages "
            "proteins for transport."
        )
    }
]


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

if "score" not in st.session_state:
    st.session_state.score = 0


# ---------------------------------
# TOPIC SELECTION
# ---------------------------------

st.header("1. Choose Your Revision Topic")

subject = st.selectbox(
    "Subject",
    ["Biology"]
)

topic = st.selectbox(
    "Topic",
    ["Cell Structure"]
)

confidence = st.radio(
    "How confident are you with this topic?",
    [
        "🔴 Red - Not confident",
        "🟠 Amber - Somewhat confident",
        "🟢 Green - Very confident"
    ]
)


# ---------------------------------
# START QUIZ
# ---------------------------------

if not st.session_state.quiz_started:

    if st.button("Start Revision", type="primary"):

        st.session_state.quiz_started = True
        st.session_state.quiz_submitted = False

        st.rerun()


# ---------------------------------
# QUIZ INTERFACE
# ---------------------------------

if st.session_state.quiz_started:

    st.divider()

    st.header("2. Revision Quiz")

    st.write(f"**Subject:** {subject}")
    st.write(f"**Topic:** {topic}")

    with st.form("quiz_form"):

        student_answers = []

        for i, question in enumerate(questions):

            st.subheader(f"Question {i + 1}")

            st.write(question["question"])

            answer = st.radio(
                "Select your answer:",
                question["options"],
                index=None,
                key=f"question_{i}"
            )

            student_answers.append(answer)

        submitted = st.form_submit_button(
            "Submit Answers",
            type="primary"
        )

    if submitted:

        if None in student_answers:

            st.warning(
                "Please answer all questions before submitting."
            )

        else:

            score = 0

            for i, question in enumerate(questions):

                if student_answers[i] == question["answer"]:
                    score += 1

            st.session_state.score = score
            st.session_state.quiz_submitted = True


# ---------------------------------
# RESULTS AND FEEDBACK
# ---------------------------------

if st.session_state.quiz_submitted:

    st.divider()

    st.header("3. Your Results")

    score = st.session_state.score

    performance = (score / len(questions)) * 100

    st.metric(
        label="Quiz Score",
        value=f"{score}/{len(questions)}"
    )

    st.progress(performance / 100)

    st.write(f"**Performance:** {performance:.0f}%")

    # ---------------------------------
    # ADAPTIVE RECOMMENDATIONS
    # ---------------------------------

    st.header("4. Your Personalised Recommendation")

    if performance < 50:

        st.error(
            "This topic needs further revision. "
            "We recommend revisiting the fundamentals."
        )

        next_difficulty = "Foundation"

    elif performance < 80:

        st.warning(
            "Good progress! Continue practising "
            "to strengthen your understanding."
        )

        next_difficulty = "Standard"

    else:

        st.success(
            "Excellent work! You're ready for "
            "more challenging questions."
        )

        next_difficulty = "Challenge"

    # ---------------------------------
    # CONFIDENCE COMPARISON
    # ---------------------------------

    if "Green" in confidence and performance < 50:

        st.info(
            "You rated your confidence as high, "
            "but your quiz performance suggests "
            "you may need additional practice."
        )

    elif "Red" in confidence and performance >= 80:

        st.info(
            "You rated your confidence as low, "
            "but your results suggest you understand "
            "this topic better than you expected!"
        )

    st.write(
        f"**Recommended next difficulty:** {next_difficulty}"
    )

    # ---------------------------------
    # ANSWER EXPLANATIONS
    # ---------------------------------

    st.header("5. Question Explanations")

    for i, question in enumerate(questions):

        with st.expander(f"Question {i + 1}"):

            st.write(
                f"**Correct answer:** {question['answer']}"
            )

            st.write(question["explanation"])


# ---------------------------------
# RESET QUIZ
# ---------------------------------

if st.session_state.quiz_submitted:

    if st.button("Start Again"):

        st.session_state.quiz_started = False
        st.session_state.quiz_submitted = False
        st.session_state.score = 0

        for i in range(len(questions)):
            st.session_state.pop(f"question_{i}", None)

        st.rerun()