import streamlit as st
import calendar
from datetime import date
from google import genai
from llm_functions import generate_questions, get_specification_topics
from adaptive_learning import select_revision_topics, get_revision_recommendation, update_topic_progress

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
    @import url('https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap');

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
        color: #A81200 !important;
    }

    /* Buttons */
    div.stButton > button {
        width: 100%;
        background-color: #F8C5AA;
        color: #A81200;
        border: 2px solid #A81200;
        border-radius: 12px;
        font-weight: bold;
        font-size: 18px;
        padding: 15px;
    }

    div.stButton > button:hover {
        background-color: #F4B18E;
        color: #A81200;
        border-color: #A81200;
    }


    /* Quiz question */
    .question-box {
        background-color: #FCE8D0;
        padding: 35px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 40px;
    }

    .question-number {
        font-size: 18px;
        color: #A81200;
        font-weight: bold;
    }

    .question-text {
        font-size: 28px;
        color: #A81200;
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
        color: #A81200;
        font-weight: bold;
    }

    /* Section titles */
    .section-title {
        text-align: center;
        color: #A81200;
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
        width: 200px !important;
        height: 200px !important;
        border-radius: 50% !important;
        margin: 15px auto !important;

        background-color: #F8C5AA !important;
        border: 3px solid #F47E48 !important;
        color: #A81200 !important;

        font-size: 28px !important;
        font-weight: bold !important;

        display: flex;
        align-items: center;
        justify-content: center;

        margin: 30px auto;
    }

    .st-key-start_button button:hover {
        background-color: #F4B18E !important;
        border-color: #A81200 !important;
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

    /* Font and text colour */
    .stApp, .stApp p, .stApp label, .stApp button, .stApp h1, .stApp h2, .stApp h3 {
        font-family: 'Lexend', sans-serif;
    }
    .stApp p { color: #3B2A22; }
    .stApp button p { color: inherit; }
    h2, h3 { color: #3B2A22 !important; }

    /* Home panels */
    .st-key-home_panels div[data-testid="stColumn"] {
        background-color: #FCE8D0;
        border-radius: 20px;
        padding: 20px;
    }

    /* Calendar */
    .calendar {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 6px;
        max-width: 380px;
        margin: 10px auto;
        text-align: center;
        color: #3B2A22;
    }
    .calendar-day {
        aspect-ratio: 1;
        border-radius: 50%;
        border: 2px solid white;
        background: white;
        display: flex;
        justify-content: center;
        align-items: center;
        box-sizing: border-box;
    }
    .calendar-completed { background: #F8C5AA; border-color: #F47E48; }
    .calendar-today { border: 3px solid #3B2A22; font-weight: bold; }
    .calendar-key { text-align: center; font-size: 14px; color: #3B2A22; }

    /* Quiz */
    .question-box { text-align: left; padding: 24px; }
    .question-text { font-size: 24px; color: #3B2A22; margin-top: 0; }
    .quiz-status { display: flex; justify-content: space-between; color: #3B2A22; }
    div[data-testid="stRadio"] > div[role="radiogroup"] { width: 100%; }
    div[data-testid="stRadio"] label { width: 100%; border: 2px solid transparent; }
    div[data-testid="stRadio"] label:has(input:checked) { border-color: #A81200; }

    .calendar, .calendar-key, .section-title { font-family: 'Lexend', sans-serif; }
    div.st-key-start_button button { margin: 50px auto !important; }

    /* Space below progress and timer */
    .quiz-status { margin-bottom: 24px; }
    .quiz-status, .question-text { font-family: 'Lexend', sans-serif; }
    .question-box { margin-bottom: 12px; }

    /* Full-width answers and buttons */
    .stElementContainer:has(.stRadio), .stRadio,
    .stRadio [role="radiogroup"], .stRadio [role="radiogroup"] > *,
    .stRadio label,
    .stElementContainer:has(.stButton), .stButton {
        width: 100% !important;
    }

    /* Make Submit the main action */
    .st-key-submit_button button {
        background-color: #A81200 !important;
        color: white !important;
    }

    /* Make AI Tutor quieter */
    .st-key-tutor_button button { background: transparent; border-width: 1px; }

    /* Calendar hover */
    .calendar-day { transition: transform 0.2s ease, box-shadow 0.2s ease; }
    .calendar-day:hover {
        transform: scale(1.12);
        box-shadow: 0 3px 8px rgba(168, 18, 0, 0.3);
    }

    /* Icon navigation, top left */
    .st-key-nav_bar {
        position: fixed;
        top: 10px;
        left: 16px;
        z-index: 1000000;
        display: flex;
        flex-direction: row !important;
        width: auto !important;
    }
    .st-key-nav_bar .stElementContainer,
    .st-key-nav_bar .stButton {
        width: 44px !important;
    }
    .st-key-nav_bar button {
        width: 44px !important;
        height: 44px;
        padding: 0 !important;
        background: transparent !important;
        border: none !important;
    }
    .st-key-nav_bar button:hover {
        background: #F8C5AA !important;
    }

    /* Small app title, top left */
    .nav-title {
        position: fixed;
        top: 16px;
        left: 20px;
        z-index: 1000001;
        font-family: 'Lexend', sans-serif;
        font-size: 22px;
        font-weight: 600;
        line-height: 32px;
        color: #A81200;
    }

    /* Icons sit to the right of the title */
    .st-key-nav_home, .st-key-nav_setup {
        position: fixed !important;
        top: 10px !important;
        width: 44px !important;
    }
    .st-key-nav_home { left: 190px !important; }
    .st-key-nav_setup { left: 242px !important; }

    /* Keep page content below the bar */
    .block-container { padding-top: 4.5rem !important; }

    /* ---------------------------------
   SUBJECT SETUP PAGE
    --------------------------------- */

    /* Page title */
    .setup-title {
        color: #A81200 !important;
        font-size: 34px;
        font-weight: bold;
        margin: 20px 0;
    }

    /* Panel headings */
    .setup-heading {
        color: #A81200;
        font-size: 26px;
        font-weight: bold;
        margin-bottom: 8px;
    }

    /* Two cream panels */
    .st-key-setup_panels > div[data-testid="stHorizontalBlock"]
    > div[data-testid="stColumn"] {
        background-color: #FCE8D0;
        border-radius: 24px;
        padding: 22px;
        border: 1px solid #F4C9A6;
    }

    /* Subject selection buttons */
    .st-key-setup_panels div.stButton > button {
        font-size: 15px;
        padding: 12px 8px;
        border-radius: 12px;
        background-color: white;
        border: 1px solid #F4C9A6;
        color: #3B2A22;
    }

    /* Selected subjects */
    .st-key-setup_panels div.stButton > button:has(p):hover {
        background-color: #F8C5AA;
    }

    /* Confidence rating rows */
    .st-key-setup_panels div[data-testid="stRadio"] label {
        background-color: transparent;
        padding: 5px;
        margin-bottom: 0;
        font-size: 14px;
    }

    /* Save button */
    .st-key-save_setup button {
        background-color: #A81200 !important;
        color: white !important;
        border-color: #A81200 !important;
    }

    .st-key-save_setup button p {
        color: white !important;
    }

    .setup-heading { font-family: 'Lexend', sans-serif; }

    /* Cream panels */
    .st-key-subject_panel, .st-key-confidence_panel {
        background: #FCE8D0;
        border-radius: 24px;
        padding: 22px;
    }

    /* Selected subjects and active tab */
    .st-key-setup_panels div.stButton > button[data-testid="stBaseButton-primary"] {
        background: #F8C5AA;
        border: 2px solid #A81200;
    }

    /* White topic rows */
    [class*="st-key-topic_"] { background: white; border-radius: 12px; }

    /* Ratings in one line */
    .st-key-confidence_panel .stRadio [role="radiogroup"] {
        flex-direction: row;
        flex-wrap: wrap;
        gap: 8px;
    }
    .st-key-confidence_panel .stRadio [role="radiogroup"] > *,
    .st-key-confidence_panel .stRadio label {
        width: auto !important;
    }
    .st-key-confidence_panel .stRadio label {
        border-radius: 20px;
        padding: 5px 10px;
    }

    /* Correct answer feedback */
    div[data-testid="stAlert"]:has([data-testid="stIconSuccess"]) {
        border-radius: 14px;
    }

    /* Incorrect answer feedback */
    div[data-testid="stAlert"]:has([data-testid="stIconError"]) {
        border-radius: 14px;
    }

    /* Correct selected answer */
    .st-key-answer-correct
    div[data-testid="stRadio"] label:has(input:checked) {
        background-color: #D9F2D9 !important;
        border: 2px solid #4CAF50 !important;
        border-radius: 12px;
    }

    /* Incorrect selected answer */
    .st-key-answer-incorrect
    div[data-testid="stRadio"] label:has(input:checked) {
        background-color: #FADBD8 !important;
        border: 2px solid #E74C3C !important;
        border-radius: 12px;
    }

    /* Keep unselected answers white */
    .st-key-answer-correct
    div[data-testid="stRadio"] label:not(:has(input:checked)),
    .st-key-answer-incorrect
    div[data-testid="stRadio"] label:not(:has(input:checked)) {
        background-color: white !important;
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

if "topic_progress" not in st.session_state:
    st.session_state.topic_progress = {}

if "show_timer" not in st.session_state:
    st.session_state.show_timer = True
else:
    st.session_state.show_timer = st.session_state.show_timer


# Selected A-level subjects
if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

# Currently displayed subject
if "active_subject" not in st.session_state:
    st.session_state.active_subject = None

# Exam board selected for each subject
if "subject_boards" not in st.session_state:
    st.session_state.subject_boards = {}

# Confidence ratings for individual topics
if "confidence_ratings" not in st.session_state:
    st.session_state.confidence_ratings = {}

# Today's questions
if "questions" not in st.session_state:
    st.session_state.questions = []

# Quiz variables
if "answer_submitted" not in st.session_state:
    st.session_state.answer_submitted = False

if "show_explanation" not in st.session_state:
    st.session_state.show_explanation = False

if "answer_correct" not in st.session_state:
    st.session_state.answer_correct = None

if "selected_revision_topics" not in st.session_state:
    st.session_state.selected_revision_topics = []

# ---------------------------------
# SUBJECTS AND TOPICS
# ---------------------------------

subject_topics = {
    "Geography": [
        "Physical geography",
        "Human geography",
        "Geographical skills",
        "Fieldwork"
    ],
    "Biology": [
        "Biological molecules",
        "Cells",
        "Organisms and exchange",
        "Genetics and variation"
    ],
    "Chemistry": [
        "Physical chemistry",
        "Inorganic chemistry",
        "Organic chemistry"
    ],
    "Mathematics": [
        "Pure mathematics",
        "Statistics",
        "Mechanics"
    ],
    "Psychology": [
        "Social influence",
        "Memory",
        "Attachment",
        "Research methods"
    ],
    "English Literature": [
        "Drama",
        "Poetry",
        "Prose",
        "Literary analysis"
    ]
}

exam_boards = ["AQA", "Edexcel", "OCR"]

# ---------------------------------
# ICON NAVIGATION
# ---------------------------------

st.markdown('<div class="nav-title">StudyInSeven</div>', unsafe_allow_html=True)

with st.container(key="nav_bar"):

    if st.button("", icon=":material/home:", help="Home", key="nav_home"):
        st.session_state.page = "home"
        st.rerun()

    if st.button("", icon=":material/tune:", help="Set up subjects", key="nav_setup"):
        st.session_state.page = "setup"
        st.rerun()


# ---------------------------------
# HOME PAGE
# ---------------------------------

if st.session_state.page == "home":

    with st.container(key="home_panels"):

        start_col, calendar_col = st.columns([1.3, 1], gap="large")

        with start_col:
            st.markdown(
                '<h2 style="text-align:center;">Seven minutes today?</h2>',
                unsafe_allow_html=True
            )

            if st.button("Start\n07:00", key="start_button", type="primary"):
                
                # Get the student's Edexcel Geography ratings
                geography_ratings = {}
                for (subject, board, code), rating in (st.session_state.confidence_ratings.items()):
                    if subject == "Geography" and board == "Edexcel":
                        geography_ratings[code] = rating
                # Select the three lowest-confidence topics
                topics_to_revise = select_revision_topics(geography_ratings,st.session_state.topic_progress,number_of_topics=3)
                st.session_state.selected_revision_topics = topics_to_revise



                with st.spinner("Preparing your revision questions..."):

                    client = genai.Client(api_key="")
                    questions = generate_questions(
                        subject="Geography",
                        exam_board="Edexcel",
                        topics_to_generate=topics_to_revise
                    )

                st.session_state.questions = questions
                st.session_state.page = "quiz"
                st.session_state.question_number = 0
                st.session_state.score = 0
                st.session_state.answer_submitted = False
                st.session_state.show_explanation = False
                st.rerun()

        with calendar_col:
            today = date.today()
            first_weekday, days_in_month = calendar.monthrange(
                today.year, today.month
            )
            # Example study data
            dec_dates = {date(2026, 12, d) for d in
                         [4, 5, 6, 7, 8, 9, 10, 11,
                          12, 13, 17, 18, 19, 20, 21, 23]}
            jan_dates = {date(2027, 1, d) for d in
                        [4, 5, 6, 7, 8, 9, 10, 11,
                        12, 13, 17, 18, 19, 20, 21, 23]}
            completed = dec_dates | jan_dates

            st.markdown(
                f'<div class="section-title">{today:%B %Y}</div>',
                unsafe_allow_html=True
            )

            html = '<div class="calendar">'
            for name in ["M", "T", "W", "T", "F", "S", "S"]:
                html += f'<b>{name}</b>'
            html += '<span></span>' * first_weekday

            for day in range(1, days_in_month + 1):
                current = date(today.year, today.month, day)
                css_class = "calendar-day"
                if current in completed:
                    css_class += " calendar-completed"
                if current == today:
                    css_class += " calendar-today"
                html += f'<div class="{css_class}">{day}</div>'

            html += '</div>'
            st.markdown(html, unsafe_allow_html=True)


# ---------------------------------
# SUBJECT SETUP PAGE
# ---------------------------------

elif st.session_state.page == "setup":

    st.markdown(
        '<h2 class="setup-title">Set up your revision</h2>',
        unsafe_allow_html=True
    )

    with st.container(key="setup_panels"):

        subject_col, confidence_col = st.columns(
            [1, 1.7],
            gap="large"
        )

        # ---------------------------------
        # LEFT PANEL: SUBJECT SELECTION
        # ---------------------------------

        with subject_col.container(key="subject_panel"):

            st.markdown(
                """
                    <div class="setup-heading">1. Choose your subjects</div>
                    <p>Select all the A-levels you study.</p>
                """,
                unsafe_allow_html=True
            )

            subjects = list(subject_topics.keys())

            for i in range(0, len(subjects), 2):

                cols = st.columns(2, gap="small")

                for col, subject in zip(
                    cols,
                    subjects[i:i + 2]
                ):

                    with col:

                        selected = (
                            subject in st.session_state.selected_subjects
                        )

                        if st.button(
                            subject,
                            key=f"select_{subject}",
                            type="primary" if selected else "secondary",
                            icon=(":material/check_box:" if selected
                                  else ":material/check_box_outline_blank:"),
                            use_container_width=True
                        ):

                            if selected:
                                st.session_state.selected_subjects.remove(
                                    subject
                                )
                            else:
                                st.session_state.selected_subjects.append(
                                    subject
                                )

                            st.rerun()
            st.write(
                f"{len(st.session_state.selected_subjects)} "
                "subjects selected"
            )

        # ---------------------------------
        # RIGHT PANEL: CONFIDENCE RATINGS
        # ---------------------------------

        with confidence_col.container(key="confidence_panel"):

            st.markdown(
                """
                    <div class="setup-heading">2. Rate your confidence</div>
                    <p>How confident do you feel about each topic?</p>
                """,
                unsafe_allow_html=True
            )

            selected_subjects = st.session_state.selected_subjects

            if not selected_subjects:

                st.info(
                    "Select a subject on the left to begin."
                )

            else:

                if (
                    st.session_state.active_subject
                    not in selected_subjects
                ):
                    st.session_state.active_subject = (
                        selected_subjects[0]
                    )

                # SUBJECT TABS AND EXAM BOARD
                tab_col, board_col = st.columns(
                    [2, 1],
                    gap="small",
                    vertical_alignment="bottom"
                )

                with tab_col:

                    tabs = st.columns(
                        len(selected_subjects),
                        gap="small"
                    )

                    for tab, subject in zip(
                        tabs,
                        selected_subjects
                    ):

                        with tab:

                            if st.button(
                                subject,
                                key=f"tab_{subject}",
                                type=("primary"
                                      if subject == st.session_state.active_subject
                                      else "secondary"),
                                use_container_width=True
                            ):

                                st.session_state.active_subject = subject
                                st.rerun()

                active_subject = st.session_state.active_subject

                with board_col:

                    board = st.selectbox(
                        "Exam board",
                        exam_boards,
                        key=f"board_{active_subject}"
                    )

                    st.session_state.subject_boards[
                        active_subject
                    ] = board

                # TOPIC CONFIDENCE RATINGS
                if active_subject == "Geography" and board == "Edexcel":
                    topics = get_specification_topics("Edexcel", "Geography")
                else:
                    topics = {}

                st.write("")

                for code, title in topics.items():

                    with st.container(border=True):

                        topic_col, rating_col = st.columns(
                            [1, 1.5],
                            vertical_alignment="center"
                        )

                        with topic_col:

                            st.write(f"**{code}: {title}**")

                        with rating_col:

                            rating = st.radio(
                                f"Confidence for {code}",
                                ["Red", "Amber", "Green"],
                                index=None,
                                horizontal=True,
                                key=f"rating_{active_subject}_{board}_{code}",
                                label_visibility="collapsed"
                            )

                            if rating is not None:

                                st.session_state.confidence_ratings[
                                    (active_subject, board, code)
                                ] = rating

                # PROGRESS
                rated = sum(
                    (active_subject, board, topic)
                    in st.session_state.confidence_ratings
                    for topic in topics
                )

                st.write(
                    f"{rated} of {len(topics)} "
                    f"{active_subject} topics rated"
                )

                # SAVE BUTTON
                if st.columns([1.6, 1])[1].button(
                    "Save and continue",
                    key="save_setup",
                    use_container_width=True
                ):

                    st.session_state.page = "home"
                    st.rerun()


# ---------------------------------
# QUIZ PAGE
# ---------------------------------

elif st.session_state.page == "quiz":

    questions = st.session_state.questions

    _, quiz_col, _ = st.columns([1, 3, 1])

    with quiz_col:
        index = st.session_state.question_number

        if index < len(questions):

            question = questions[index]

            st.markdown(
                f"""
        <div class="question-box">
            <div class="question-text">
                {question["question"]}
            </div>
        </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                '<div style="height: 20px;"></div>',
                unsafe_allow_html=True
            )

            # Answer selection

            if st.session_state.answer_submitted:
                if st.session_state.answer_correct:
                    feedback_class = "answer-correct"
                else:
                    feedback_class = "answer-incorrect"
            else:
                feedback_class = ""

            with st.container(key=feedback_class or "answer-default"):
            
                answer = st.radio(
                    "Select your answer:",
                    question["options"],
                    index=None,
                    key=f"answer_{index}",
                    label_visibility="collapsed",
                    disabled=st.session_state.answer_submitted
                )

            # BEFORE ANSWER SUBMISSION
            if not st.session_state.answer_submitted:

                if st.button("Submit answer", type="primary"):

                    if answer is None:
                        st.warning("Please select an answer.")

                    else:
                        st.session_state.answer_submitted = True

                        if answer == question["answer"]:
                            st.session_state.score += 1
                            st.session_state.answer_correct = True
                        else:
                            st.session_state.answer_correct = False

                        # Update topic progress based on the answer
                        topic_code = question["key_idea_code"]

                        st.session_state.topic_progress = update_topic_progress(st.session_state.topic_progress, topic_code, st.session_state.answer_correct)

                        st.rerun()

            # AFTER ANSWER SUBMISSION
            else:

                if answer == question["answer"]:

                    st.success("Correct! Well done!")

                else:

                    st.info(
                        f"Not quite! The correct answer is: "
                        f"{question['answer']}"
                    )

                    st.markdown(
                        '<div style="height: 10px;"></div>',
                        unsafe_allow_html=True
                    )

                # AI TUTOR BUTTON
                if st.button("✨ Explain this answer"):

                    st.session_state.show_explanation = (
                        not st.session_state.show_explanation
                    )

                if st.session_state.show_explanation:

                    st.info(
                        question.get(
                            "explanation",
                            "No explanation available."
                        )
                    )

                # NEXT QUESTION
                if st.button("Next question", type="primary"):

                    st.session_state.question_number += 1
                    st.session_state.answer_submitted = False
                    st.session_state.show_explanation = False
                    st.session_state.answer_correct = None

                    st.rerun()

        else:
            st.success("Revision complete!")

            st.markdown(
                f"""
            <div style="
                width: 100%;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                margin: 30px 0 50px 0;
            ">
                <p style="font-size: 24px; margin: 0; text-align: center;">
                    Your score
                </p>
                <div style="
                    font-size: 80px;
                    font-weight: bold;
                    color: #F47E48 !important;
                    line-height: 1.2;
                    text-align: center;
                    margin-top: 10px;
                ">
                    {st.session_state.score}/{len(questions)}
                </div>
            </div>
                """,
                unsafe_allow_html=True
            )

            st.subheader("Your revision recommendations")

            today = date.today().isoformat()

            # Only topics revised today
            todays_topics = {
                code: progress
                for code, progress in st.session_state.topic_progress.items()
                if progress["last_revised"] == today
            }

            if not todays_topics:
                st.info("No topics revised today.")

            else:
                for code, progress in todays_topics.items():

                    with st.container(border=True):

                        col1, col2 = st.columns([2, 1])

                        with col1:
                            st.markdown(f"### Topic {code}")
                            st.write(
                                f"Next revision: "
                                f"**{progress['next_revision']}**"
                            )

                        with col2:
                            st.metric(
                                "Success rate",
                                f"{progress['success_rate']:.0f}%"
                            )

                            st.progress(
                                progress["success_rate"] / 100
                            )

            if st.button("Return home"):
                st.session_state.page = "home"
                st.rerun()