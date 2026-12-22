MIN_QUESTION_LENGTH = 3


def validate_question_payload(payload):
    """Validate the JSON body for POST /api/ask.

    Return:
        (question, None) when valid
        (None, error_dict) when invalid
    """
    # Make sure payload is a dictionary
    if not isinstance(payload, dict):
        return None, {
            "error": "invalid_request",
            "message": "Request body must be a JSON object.",
        }

    # Make sure the payload contains a question field
    if "question" not in payload:
        return None, {
            "error": "missing_question",
            "message": "Payload requires question field."
        }

    # Make sure the question is a string 
    if not isinstance(payload['question'], str):
        return None, {
            "error": "invalid_question",
            "message": "Question must be a string."
        }

    # Strip white space and make sure question isn't empty.
    question = payload['question'].strip()
    if question == "":
        return None, {
            "error": "empty_question",
            "message": "Question cannot be blank"
        }
    if len(question) < MIN_QUESTION_LENGTH:
        return None, {
            "error": "short_question",
            "message": "Question is too short."
        }

    return (question, None)