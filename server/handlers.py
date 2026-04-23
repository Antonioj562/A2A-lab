# server/handlers.py
async def handle_task(request) -> str:
    text_parts = [p.text for p in request.message.parts if p.type == 'text']

    if not text_parts:
        return ""

    combined = ' '.join(text_parts).strip()

    # Subtask 16:
    if combined.lower().startswith("!summarise"):
        return "This is a short summary of the provided text."

    # Default: echo
    return combined