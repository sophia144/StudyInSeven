from google import genai
from google.genai import types
import json
import pymupdf

# stand-in list for topics to revise today 
# list_structure = [Key Idea number, Key Idea number]
topics_to_revise = ["1.3", "1.8"]

# -----------------------------------------------------------------------------
# Function to convert a PDF specification into a structured JSON file of topics
# -----------------------------------------------------------------------------

client = genai.Client(api_key="")

# Turns PDF specification into structured JSON for revision question generation
# ONLY RUN ONCE PER SUBJECT, PER EXAM BOARD. DO NOT RUN REPEATEDLY.
def ingest_specification(exam_board, subject):

    # converting the pdf to text
    specification = pymupdf.open(f"{exam_board}/{subject}/specification.pdf")
    topics = open(f"{exam_board}/{subject}/topics.json", "w", encoding="utf-8")
    debug_topics = open(f"{exam_board}/{subject}/debug_topics.txt", "w", encoding="utf-8")
    raw_text = ""

    # temporarily limiting which pages are read for PoC 
    page_numbers = [14, 15, 16, 17, 18, 19, 20, 21]
    for page_number in page_numbers:
            page = specification[page_number - 1]
            raw_text += "\n" + page.get_text()

    # extracting topic information using Gemini
    spec_prompt = f"""
        You are processing part of an A-level subject specification.
        Your task is to convert the supplied specification into structured JSON that can be used to generate revision questions.

        Follow this EXACT JSON structure:

        {{
            "area_of_study_number": {{
                "title": "Example Area Title",
                "topics": [
                    {{
                        "topic_number": 1,
                        "topic_title": "Example Topic Title",
                        "overview": "Brief overview of the topic",
                        "enquiry_questions": [
                            {{
                                "enquiry_question_number": 1,
                                "enquiry_question_title": "Example enquiry question?",
                                "key_ideas": [
                                    {{
                                        "key_idea_code": "1.1",
                                        "title": "Example key idea title",
                                        "shortened_title": "Shortened key idea title (a few words)",
                                        "content": [
                                            "First required knowledge point",
                                            "Second required knowledge point",
                                            "Third required knowledge point"
                                        ]
                                    }},
                                    {{
                                        "key_idea_code": "1.2",
                                        "title": "Another key idea title",
                                        "shortened_title": "Shortened key idea title (a few words)",
                                        "content": [
                                            "First required knowledge point",
                                            "Second required knowledge point"
                                        ]
                                    }}
                                ]
                            }}
                        ]
                    }}
                ]
            }}
        }}

        INSTRUCTIONS:

        1. Follow the JSON structure shown above exactly.
        2. Include every area of study, topic, enquiry question and key idea present in the supplied specification.
        3. Preserve the original topic numbers, enquiry question numbers and key idea codes.
        4. Preserve the official topic titles and enquiry question titles wherever possible.
        5. The "overview" should briefly summarise the topic without introducing information not present in the specification.
        6. The "content" field must be a list of strings describing the specific knowledge students are required to learn, keeping the content verbatim from the specification where possible.
        7. Do not omit important knowledge, processes, theories, models, terminology or examples specified in the document.
        8. Do not invent information or add knowledge that is not supported by the supplied specification.
        9. Preserve optional topics separately. For example, Option 2A and Option 2B must not be combined.
        10. If the supplied text contains only part of a specification, structure only the information provided. Do not invent missing sections.
        11. Return ONLY valid JSON. Do not include explanations, Markdown or code fences.
        12. Do not copy the example placeholder values into the output. Replace them with information extracted from the specification.

        SPECIFICATION TO PROCESS:

        {raw_text}
    """

    # Prompting LLM
    response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=spec_prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json")
    )

    debug_topics.write(response.text)

    # Writing output to JSON file for persistence
    json.dump(
        json.loads(response.text),
        topics,
        indent=4,
        ensure_ascii=False
    )

    specification.close()
    topics.close()

# Fetches details of the topics selected for revision from the structured JSON specification
def fetch_topic_details(exam_board, subject, topic_list):

    filename = f"{exam_board}/{subject}/topics.json"
    spec_json =  open(filename, "r", encoding="utf-8")
    spec = json.load(spec_json)
    selected_topics = []

    for area in spec.values():
        for topic in area["topics"]:
            for enquiry in topic["enquiry_questions"]:
                for key_idea in enquiry["key_ideas"]:
                    if key_idea["key_idea_code"] in topic_list:
                        selected_topics.append(key_idea)

    return selected_topics

# Retrieves all topics available for revision from the structured JSON specification
def get_specification_topics(exam_board, subject):
    filename = f"{exam_board}/{subject}/topics.json"
    file = open(filename, "r", encoding="utf-8")
    spec = json.load(file)
    topics = {}

    for area in spec.values():
        for topic in area["topics"]:
            for enquiry in topic["enquiry_questions"]:
                for key_idea in enquiry["key_ideas"]:
                    code = key_idea["key_idea_code"]
                    title = key_idea["shortened_title"]
                    topics[code] = title
    return topics

# Generates multiple-choice revision questions for the selected topics using the structured JSON specification
def generate_questions(exam_board, subject, topics_to_generate):

    # Retrieve relevant specification content
    topic_details = fetch_topic_details(exam_board, subject, topics_to_generate)

    if topic_details is None:
        raise ValueError(f"Topics {topics_to_generate} not found in specification.")

    number_of_questions = 5

    # Prompt LLM
    question_prompt = f"""
        You are an A-level {subject} revision tutor.

        The student is studying:
        Subject: {subject}
        Exam board: {exam_board}
        Topics: {topics_to_generate}

        Generate {number_of_questions} multiple-choice revision questions using the specification content provided below.

        Requirements:
        1. Questions must be relevant to the selected topic.
        2. Questions must assess knowledge required by the specification.
        3. Each question must have exactly 3 answer options.
        4. Each question must have exactly one correct answer.
        5. Include a short explanation of the correct answer.
        8. Return valid JSON only.

        Return a JSON array using this structure:

        [
            {{
                "question": "Example question?",
                "options": [
                    "Option A",
                    "Option B",
                    "Option C"
                ],
                "answer": "Option A",
                "explanation": "Explanation of the correct answer."
                "key_idea_code": "Key Idea Code"
            }}
        ]

        Specification content:
        {topic_details}
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=question_prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json")
    )

    questions = json.loads(response.text)

    # Validation
    if not isinstance(questions, list):
        raise ValueError("Gemini did not return a list.")

    for question in questions:
        required_fields = ["question","options","answer","explanation", "key_idea_code"]

        for field in required_fields:
            if field not in question:
                raise ValueError(f"Missing field: {field}")

        if len(question["options"]) != 3:
            raise ValueError("Question must have 3 options.")

        if question["answer"] not in question["options"]:
            raise ValueError("Correct answer not found in options.")

    return questions