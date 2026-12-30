from google import genai
from google.genai import types
import json
import pymupdf

client = genai.Client(api_key="API_KEY_HERE")



def ingest_specification(exam_board, subject):

    # converting the pdf to text

    specification = pymupdf.open(f"{exam_board}/{subject}/specification.pdf")
    topics = open(f"{exam_board}/{subject}/topics.json", "w", encoding="utf-8")
    raw_text = ""

    # temporarily limiting which pages are read for PoC 

    page_numbers = [14, 15, 16, 17, 18, 19, 20, 21]

    for page_number in page_numbers:
            page = specification[page_number - 1]
            raw_text += "\n" + page.get_text()

    # extracting topic information using Gemini

    spec_prompt = f"""
        You are processing an A-level subject specification
        for use in an adaptive revision application.

        Organise the following specification into structured JSON.

        The structure should contain:
        - Areas of study
        - Topics within each area
        - Topic numbers and titles
        - Topic overviews
        - Enquiry questions
        - Key ideas and their specification codes
        - Content describing the knowledge students must learn

        Requirements:
        1. Preserve all key knowledge from the original specification.
        2. Do not invent additional information.
        3. Preserve specification codes such as 1.1, 1.2 and 2A.1.
        4. Clearly distinguish between topics and enquiry questions.
        5. Preserve optional topics as separate options.
        6. Return valid JSON only.
        7. Do not include Markdown formatting or code fences.

        Specification:

        {raw_text}
    """

    response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=spec_prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json")
    )

    json.dump(
        json.loads(response.text),
        topics,
        indent=4,
        ensure_ascii=False
    )

    specification.close()
    topics.close()
    


ingest_specification('Edexcel', 'Geography')


def generate_questions():

    # Read local files
    
    with open("current_topics.txt", "r", encoding="utf-8") as f:
        topics = f.read()
    with open("geo_spec_txt.txt", "r", encoding="utf-8") as f:
        specification = f.read()

    question_prompt = f"""
        You are an A-Level Geography tutor.
        Generate 3 multiple-choice questions based on these topics:
        {topics}
        Use only the following specification content:
        {specification}
        Each question must contain:
        - A question
        - Three possible answers
        - One correct answer
        - A short explanation
        Return the questions as a Python list of dictionaries.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=question_prompt
    )

    return response.text