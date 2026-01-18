def detect_intent(user_input: str) -> str:

    text = user_input.lower()

    delete_keywords = [
        "delete", "remove", "drop", "clear"
    ]
    if any(word in text for word in delete_keywords):
        return "DELETE"

    update_keywords = [
        "update", "change", "modify", "set"
    ]
    if any(word in text for word in update_keywords):
        return "UPDATE"

    create_keywords = [
        "add", "insert", "create", "new"
    ]
    if any(word in text for word in create_keywords):
        return "CREATE"

    return "READ"
