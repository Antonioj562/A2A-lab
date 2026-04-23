# client/client.py
import httpx
import uuid
from typing import Any, Optional, List


class A2AClient:
    """Minimal A2A-compliant client."""

    def __init__(self, agent_url: str):
        self.agent_url = agent_url.rstrip('/')
        self._card = None  # cached Agent Card
        self._http = httpx.Client(timeout=30)

    # ── 1. Discovery ─────────────────────────────────────────────
    ### Subtask 43: Add logging
    def fetch_agent_card(self) -> dict:
        """Fetch and cache the Agent Card."""
        if self._card is None:
            url = f"{self.agent_url}/.well-known/agent.json"
            print(f'[REQUEST] GET {url}')

            resp = self._http.get(url)
            resp.raise_for_status()
            print(f'[RESPONSE] {resp.status_code} {str(resp.json())[:100]}...')
            self._card = resp.json()
        return self._card

    # Subtask 22:
    def get_skills(self) -> List[dict]:
        """Return skills list from cached Agent Card."""
        card = self.fetch_agent_card()
        return card.get("skills", [])

    # ── 2. Request Construction ──────────────────────────────────
    def _build_task(
        self,
        text: str,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
    ) -> dict:
        """Build a conformant A2A task payload."""
        return {
            "id": task_id or str(uuid.uuid4()),
            "sessionId": session_id,
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": text}],
            },
        }

    # ── 3. Send & Parse ──────────────────────────────────────────
    def send_task(self, text: str, **kwargs) -> dict:
        """Send a task and return the parsed response."""
        self.fetch_agent_card()  # ensure card is cached
        payload = self._build_task(text, **kwargs)
        url = f"{self.agent_url}/tasks/send"
        print(f'[REQUEST] POST {url}')
        print(f'[PAYLOAD] {str(payload)[:100]}...')
        resp = self._http.post(url, json=payload)
        resp.raise_for_status()
        print(f'[RESPONSE] {resp.status_code} {str(resp.json())[:100]}...')
        data = resp.json()

        # Subtask 24:
        status = data.get("status", {})
        state = status.get("state")

        if state != "completed":
            raise RuntimeError(
                f"Task failed or incomplete. State='{state}', full status={status}"
            )

        return data

    # ── 4. Helper: extract result text ───────────────────────────
    @staticmethod
    def extract_text(response: dict) -> str:
        """Pull the first text part from artifacts."""
        artifacts = response.get("artifacts", [])
        
        for artifact in artifacts:
            for part in artifact.get('parts', []):
                if part.get('type') == 'text':
                    return part.get('text', '')
                elif part.get('type') == 'file':
                    file_obj = part.get('file', {})
                    return file_obj.get('url', '')
        return ""

    # Subtask 23:
    def close(self):
        """Close underlying HTTP client."""
        self._http.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()