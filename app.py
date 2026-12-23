import streamlit as st

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="StudyInSeven",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------------------------
# CUSTOM STYLING
# ---------------------------------

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background-color: #F9DFBC;
    }

    /* Main content width */
    .block-container {
        max-width: 1400px;
        padding-top: 1.5rem;
        padding-bottom: 0.5rem;
    }

    /* Headings */
    h1, h2, h3 {
        color: #D31700 !important;
    }

    /* Buttons */
    div.stButton > button {
        width: 100%;
        background-color: #F8C5AA;
        color: #D31700;
        border: 2px solid #D31700;
        border-radius: 12px;
        font-weight: bold;
        font-size: 18px;
        padding: 15px;
    }

    div.stButton > button:hover {
        background-color: #F4B18E;
        color: #D31700;
        border-color: #D31700;
    }

    /* Calendar */
    .calendar {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        max-width: 420px;
        margin: 10px auto;
    }

    .calendar-day {
        width: min(4vw, 65px);
        height: min(4vw, 65px);
        border-radius: 50%;
        border: 2px solid white;

        display: flex;
        justify-content: center;
        align-items: center;

        font-size: 14px;
        color: #333;
        background-color: white;
    }

    .calendar-completed {
        background-color: #F8C5AA;
        border-color: #F47E48;
    }

    .calendar-today {
        border: 3px solid #222;
        font-weight: bold;
    }

    .calendar-day:hover {
        transform: scale(1.08);
        transition: transform 0.2s ease;
    }

    /* Quiz question */
    .question-box {
        background-color: #FCE8D0;
        padding: 35px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 25px;
    }

    .question-number {
        font-size: 18px;
        color: #D31700;
        font-weight: bold;
    }

    .question-text {
        font-size: 28px;
        color: #D31700;
        font-weight: bold;
        margin-top: 15px;
    }

    /* Timer panel */
    .timer-box {
        background-color: #F8C5AA;
        border: 2px solid #F47E48;
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        margin-bottom: 20px;
    }

    .timer-text {
        font-size: 45px;
        color: #D31700;
        font-weight: bold;
    }

    /* Section titles */
    .section-title {
        text-align: center;
        color: #D31700;
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    /* Radio options */
    div[data-testid="stRadio"] label {
        background-color: white;
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 10px;
        font-size: 18px;
    }

    /* Circular START button */
    .st-key-start_button button {
        width: 160px !important;
        height: 160px !important;
        border-radius: 50% !important;
        margin: 15px auto !important;

        background-color: #F8C5AA !important;
        border: 3px solid #F47E48 !important;
        color: #D31700 !important;

        font-size: 28px !important;
        font-weight: bold !important;

        display: flex;
        align-items: center;
        justify-content: center;

        margin: 30px auto;
    }

    .st-key-start_button button:hover {
        background-color: #F4B18E !important;
        border-color: #D31700 !important;
    }

    .st-key-start_button button p {
        white-space: pre-line !important;
        text-align: center;
        line-height: 1.5;
    }

    div.st-key-start_button button p {
        font-size: 30px !important;
        font-weight: bold !important;
        line-height: 1.3 !important;
        text-align: center !important;
        white-space: pre-line !important;
    }
    
    /* Hide default Streamlit menu */
    #MainMenu {
        visibility: hidden;
    }

    /* Match Streamlit's top bar to the background */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Keep the toolbar transparent with the header */
    div[data-testid="stToolbar"] {
        background: transparent !important;
    }

    /* Reduce default Streamlit spacing */
    div[data-testid="stVerticalBlock"] {
        gap: 0.5rem;
    }

    /* Reduce divider spacing */
    hr {
        margin: 0.5rem 0 !important;
    }

    /* Fix StudyInSeven title clipping */
    h1 {
        line-height: 1.4 !important;
        padding-top: 0 !important;
        padding-bottom: 5px !important;
        overflow: visible !important;
    }

    /* Centre the START button */
    div.st-key-start_button {
        display: flex !important;
        justify-content: center !important;
        width: 100% !important;
    }

    div.st-key-start_button button {
        margin: 45px auto !important;
    }

    /* Make both homepage panels the same height */
    .st-key-home_panels div[data-testid="stHorizontalBlock"]
    > div[data-testid="stColumn"] {
        background-color: #FCE8D0;
        border-radius: 20px;
        padding: 15px;
        border: 1px solid #F4C9A6;

        height: 400px;
        box-sizing: border-box;
    }

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "question_number" not in st.session_state:
    st.session_state.question_number = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "show_timer" not in st.session_state:
    st.session_state.show_timer = True


# ---------------------------------
# SAMPLE QUESTIONS
# ---------------------------------

questions = [
    {
        "question": (
            "Which process involves rock fragments "
            "being thrown against a cliff?"
        ),
        "options": [
            "Abrasion",
            "Attrition",
            "Deposition"
        ],
        "answer": "Abrasion"
    },
    {
        "question": "What is the main cause of coastal erosion?",
        "options": [
            "Wave action",
            "Photosynthesis",
            "Evaporation"
        ],
        "answer": "Wave action"
    },
    {
        "question": "What is longshore drift?",
        "options": [
            "Movement of sediment along a coastline",
            "Movement of tectonic plates",
            "Formation of clouds"
        ],
        "answer": "Movement of sediment along a coastline"
    }
]


# ---------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------

with st.sidebar:

    st.title("📚 StudyInSeven")

    if st.button("🏠 Home"):
        st.session_state.page = "home"
        st.rerun()

    if st.button("📖 Revision"):
        st.session_state.page = "quiz"
        st.rerun()


# ---------------------------------
# HOME PAGE
# ---------------------------------

if st.session_state.page == "home":

    st.title("📚 StudyInSeven")

    st.write("Your personalised A-level revision assistant")

    # Add spacing without a visible divider
    st.markdown(
        '<div style="height: 30px;"></div>',
        unsafe_allow_html=True
    )

    with st.container(key="home_panels"):

        calendar_col, start_col = st.columns(
            [1.5, 1],
            gap="large"
        )

        # CALENDAR
        with calendar_col:

            st.markdown(
                '<div class="section-title">JANUARY</div>',
                unsafe_allow_html=True
            )

            calendar_html = '<div class="calendar">'

            for day in range(1, 32):

                css_class = "calendar-day"

                if day in [
                    4, 5, 6, 7, 8, 9, 10, 11,
                    12, 13, 17, 18, 19, 20, 21, 23
                ]:
                    css_class += " calendar-completed"

                if day == 24:
                    css_class += " calendar-today"

                calendar_html += (
                    f'<div class="{css_class}">{day}</div>'
                )

            calendar_html += "</div>"

            st.markdown(
                calendar_html,
                unsafe_allow_html=True
            )

    # START SECTION
        with start_col:

            st.markdown(
                """
        <div style="text-align: center;">
            <h2 style="font-size: 32px; color: #D31700; margin: -10px 0 5px 0;">
                Ready to revise?
            </h2>
            <h3 style="font-size: 24px; color: #D31700; margin: 0 0 5px 0;">
                7 minutes a day
            </h3>
            <p style="font-size: 18px; margin: 0;">
                Small sessions. Big progress.
            </p>
        </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "START\n07:00",
                key="start_button",
                type="primary"
            ):
                st.session_state.page = "quiz"
                st.session_state.question_number = 0
                st.session_state.score = 0
                st.rerun()


# ---------------------------------
# QUIZ PAGE
# ---------------------------------

elif st.session_state.page == "quiz":

    st.title("📚 StudyInSeven")

    st.divider()

    quiz_col, side_col = st.columns(
        [2, 1],
        gap="large"
    )

    # MAIN QUIZ
    with quiz_col:

        question_index = st.session_state.question_number

        if question_index < len(questions):

            question = questions[question_index]

            st.markdown(
                f"""
                <div class="question-box">
                    <div class="question-number">
                        QUESTION {question_index + 1}
                    </div>

                    <div class="question-text">
                        {question["question"]}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            answer = st.radio(
                "Select your answer:",
                question["options"],
                index=None,
                key=f"answer_{question_index}",
                label_visibility="collapsed"
            )

            st.write("")

            if st.button("SUBMIT ANSWER", type="primary"):

                if answer is None:

                    st.warning("Please select an answer.")

                else:

                    if answer == question["answer"]:
                        st.session_state.score += 1

                    st.session_state.question_number += 1

                    st.rerun()

        else:

            st.success("Revision complete!")

            st.metric(
                "Your Score",
                f"{st.session_state.score}/{len(questions)}"
            )

            if st.button("Return Home"):

                st.session_state.page = "home"

                st.rerun()

    # SIDE PANEL
    with side_col:

        st.markdown(
            '<div class="section-title">Your Session</div>',
            unsafe_allow_html=True
        )

        st.session_state.show_timer = st.toggle(
            "Show Timer",
            value=st.session_state.show_timer
        )

        if st.session_state.show_timer:

            st.markdown(
                """
                <div class="timer-box">
                    <div class="timer-text">07:00</div>
                    <p>Time remaining</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        if st.button("✨ AI Tutor"):

            st.info(
                "The AI Tutor feature will be "
                "added in a future development stage."
            )

        st.divider()

        st.write(
            f"**Questions completed:** "
            f"{min(st.session_state.question_number, len(questions))}"
            f"/{len(questions)}"
        )