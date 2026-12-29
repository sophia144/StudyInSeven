from google import genai
import pymupdf

client = genai.Client(api_key="GEMINI_API_KEY")

def ingest_geography_specification():

    # converting the pdf to text

    specification = pymupdf.open("edexcel_geography/specification.pdf")
    raw_text = ""
    formatted_text = open("edexcel_geography/formatted_text.txt", "w", encoding="utf-8")

    page_numbers = [14, 15, 16, 17, 18, 19, 20, 21]

    for page_number in page_numbers:
            page = specification[page_number - 1]
            raw_text += "\n" + page.get_text()

    # extracting information using Gemini

    spec_prompt = f"""
        Here is part of a geography specification
        Please format it in a way suitable for use in an app, clearly differentiating topics and including only key information as to what knowledge is required by the student.
        Do not exclude any key knowledge.
        Please return your output as a string suitable for output in python.

        {raw_text}
    """

    response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=spec_prompt
    )
        
    formatted_text.writelines(response.text)

    specification.close()
    formatted_text.close()

    


ingest_geography_specification()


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