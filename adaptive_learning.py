from datetime import date, timedelta

def select_revision_topics(
    confidence_ratings,
    topic_progress,
    number_of_topics=3
):

    today = date.today()

    confidence_priorities = {
        "Red": 3,
        "Amber": 2,
        "Green": 1
    }

    topic_scores = {}

    for topic_code, confidence in confidence_ratings.items():

        priority = confidence_priorities[confidence]

        if topic_code in topic_progress:

            progress = topic_progress[topic_code]

            # Prioritise poor performance
            if progress["success_rate"] < 50:
                priority += 3

            elif progress["success_rate"] < 80:
                priority += 2

            # Prioritise topics due for revision
            if progress["next_revision"]:

                revision_date = date.fromisoformat(
                    progress["next_revision"]
                )

                if revision_date <= today:
                    priority += 2

        topic_scores[topic_code] = priority

    sorted_topics = sorted(
        topic_scores,
        key=topic_scores.get,
        reverse=True
    )

    return sorted_topics[:number_of_topics]

def get_revision_recommendation(score, total_questions):

    if total_questions == 0:
        return "No questions completed."

    performance = (score / total_questions) * 100

    if performance < 50:
        return "Revise these topics again tomorrow."

    elif performance < 80:
        return "Revise these topics again in 3 days."

    else:
        return "Revise these topics again in 7 days."

def update_topic_progress(topic_progress, topic_code, is_correct):

    today = date.today()

    if topic_code not in topic_progress:

        topic_progress[topic_code] = {
            "last_revised": None,
            "questions_attempted": 0,
            "questions_correct": 0,
            "success_rate": 0,
            "next_revision": None
        }

    progress = topic_progress[topic_code]

    # Update question statistics
    progress["questions_attempted"] += 1

    if is_correct:
        progress["questions_correct"] += 1

    # Calculate success rate
    progress["success_rate"] = (
        progress["questions_correct"]
        / progress["questions_attempted"]
    ) * 100

    # Record revision date
    progress["last_revised"] = today.isoformat()

    # Determine next revision interval
    if progress["success_rate"] < 50:
        interval = 1
    elif progress["success_rate"] < 80:
        interval = 3
    else:
        interval = 7

    progress["next_revision"] = (
        today + timedelta(days=interval)
    ).isoformat()

    return topic_progress