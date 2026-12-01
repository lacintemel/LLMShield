"""Validate and dispatch bounded JSON evidence imports."""
import json
from .conversations import Conversation, review_conversation
from .traces import Trace, review


def review_json(data):
    if len(data) > 1048576:
        raise ValueError("Evidence exceeds one MiB")
    try:
        document = json.loads(data)
    except RecursionError:
        raise ValueError("Excessive nesting") from None
    if isinstance(document, dict) and document.get("kind") == "conversation":
        return review_conversation(Conversation.model_validate(document))
    return review(Trace.model_validate(document))
