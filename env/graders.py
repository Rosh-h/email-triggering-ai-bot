def grade_action(task, action):
    expected = task["expected"]

    score = 0.0
    feedback = []

    # Category (40%)
    if action.category.lower() == expected["category"]:
        score += 0.4
    else:
        feedback.append("Incorrect category")

    # Priority (20%)
    if action.priority.lower() == expected["priority"]:
        score += 0.2
    else:
        feedback.append("Incorrect priority")

    # Entity extraction (20%)
    if "entities" in expected:
        extracted = action.extracted_entities.get("keywords", [])
        match = len(set(extracted) & set(expected["entities"]))
        score += 0.2 * (match / len(expected["entities"]))

    # Response quality (20%)
    if len(action.response.strip()) > 30:
        score += 0.2
    else:
        feedback.append("Response too short")

    return min(score, 1.0), "; ".join(feedback)