# server/agent_card.py
AGENT_CARD = {
    "id": "echo-agent-v1",
    "name": "Echo Agent",
    "version": "1.0.0",
    "description": "An agent that can echo text and summarize content.",
    "url": "https://echo-a2a-agent-794847514737.us-central1.run.app",
    "capabilities": {
        "streaming": False,
        "pushNotifications": False
    },
    "defaultInputModes": ["text/plain"],
    "defaultOutputModes": ["text/plain"],
    "skills": [
        {
            "id": "echo",
            "name": "Echo",
            "description": "Returns the user message verbatim.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        },
        # Subtask 11:
        {
            "id": "summarise",
            "name": "Summarise",
            "description": "Returns a short summary of the provided text.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        }
    ],
    # Subtask 12: 
    "contact": {
        "email": "your_email@example.com"
    }
}

# Subtask 13:
def validate_card(card: dict) -> bool:
    """
    Validates that the Agent Card contains all required fields
    according to the A2A specification.

    Required top-level fields:
    - id
    - name
    - version
    - description
    - url
    - capabilities
    - defaultInputModes
    - defaultOutputModes
    - skills
    - contact

    Required capabilities fields:
    - streaming
    - pushNotifications

    Each skill must include:
    - id
    - name
    - description
    - inputModes
    - outputModes

    Returns:
        bool: True if valid, False otherwise
    """

    required_fields = [
        "id",
        "name",
        "version",
        "description",
        "url",
        "capabilities",
        "defaultInputModes",
        "defaultOutputModes",
        "skills",
        "contact"
    ]

    for field in required_fields:
        if field not in card:
            return False

    capabilities = card.get("capabilities", {})
    if "streaming" not in capabilities or "pushNotifications" not in capabilities:
        return False

    contact = card.get("contact", {})
    if "email" not in contact:
        return False

    if not isinstance(card.get("skills"), list) or len(card["skills"]) == 0:
        return False

    required_skill_fields = [
        "id",
        "name",
        "description",
        "inputModes",
        "outputModes"
    ]

    for skill in card["skills"]:
        for field in required_skill_fields:
            if field not in skill:
                return False

    return True