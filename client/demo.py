# client/demo.py
from client import A2AClient

# Subtask 25:
def main():
    agent_url = "https://echo-a2a-agent-794847514737.us-central1.run.app"

    # Use context manager (required feature)
    with A2AClient(agent_url) as client:
        # 1. Fetch Agent Card
        card = client.fetch_agent_card()

        # 2. Print agent info
        print("=== Agent Info ===")
        print("Name:", card.get("name"))

        skills = client.get_skills()
        print("\nSkills:")
        for skill in skills:
            print("-", skill.get("name"))

        # 3. Send task
        print("\n=== Sending Task ===")
        response = client.send_task("Hello from the client!")

        # 4. Extract and print response
        text = A2AClient.extract_text(response)
        print("\n=== Response ===")
        print(text)


if __name__ == "__main__":
    main()