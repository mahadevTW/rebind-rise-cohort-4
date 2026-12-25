from openai import OpenAI

# responses.compact returns a 500 error for gpt-4o-mini and gpt-4.1-mini.
# gpt-4o-mini also rejects a history compacted by another model, so use a
# reasoning model for both compacting and continuing the chat.
MODEL = "gpt-6-luna"


def compact_conversation(conversation_history, model=MODEL, client=None):
    """Compact a conversation and return the new, shorter history.

    The result is a list of input items: append the next user message to it and
    pass it to client.responses.create(input=...). It includes an encrypted
    compaction item, so pass the items back as they are; they are not all plain
    {"role", "content"} messages.
    """
    if not conversation_history:
        return []
    client = client or OpenAI()  # reads OPENAI_API_KEY from the environment
    compacted = client.responses.compact(model=model, input=conversation_history)
    # Plain dicts can be saved as JSON and sent straight back to the API.
    return [
        item.to_dict(mode="json", exclude_none=True, warnings=False)
        for item in compacted.output
    ]


# Independent live test (makes real API calls): python app/chat_compactor.py
if __name__ == "__main__":
    client = OpenAI()
    history = [
        {"role": "user", "content": "My name is John."},
        {"role": "assistant", "content": "Nice to meet you, John."},
        {"role": "user", "content": "I work as a software engineer."},
        {"role": "assistant", "content": "That's great! Your lucky number is 7319."},
    ]

    compacted = compact_conversation(history, client=client)
    print("Items before:", len(history), "| after:", len(compacted))
    print("Item types after:", [item["type"] for item in compacted])
    assert any(item["type"] == "compaction" for item in compacted)

    # The lucky number was only in an assistant message, so recalling it shows
    # that the compaction item carries context, not just the kept user messages.
    compacted.append({
        "role": "user",
        "content": "What are my name, my profession and my lucky number?",
    })
    answer = client.responses.create(model=MODEL, input=compacted).output_text
    print("Answer:", answer)

    for fact in ("john", "software engineer", "7319"):
        assert fact in answer.lower(), f"Lost after compaction: {fact}"
    print("PASSED")
