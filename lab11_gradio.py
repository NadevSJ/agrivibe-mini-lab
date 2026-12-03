"""Lab 11: a Gradio chat page that calls your lab 7 API over HTTP, the way AgriVibe's frontend calls its backend."""

import gradio as gr
import httpx

API_URL = "http://127.0.0.1:8000/chat"


def reply(message, history):
    """Sends the message to POST /chat and shows the answer and the specialists it used."""
    try:
        response = httpx.post(API_URL, json={"message": message}, timeout=120)
        response.raise_for_status()
    except httpx.HTTPError as error:
        return f"The API did not answer ({error}). Is lab 7 running in the other terminal?"
    body = response.json()
    used = ", ".join(body["tools_called"]) or "none"
    return f"{body['answer']}\n\nSpecialists used: {used}"


demo = gr.ChatInterface(
    reply,
    title="AgriVibe mini-lab",
    examples=["How much rain fell in Ampara this week?", "How healthy is SL-PADDY-KALA-WEWA?"],
)

if __name__ == "__main__":
    demo.launch()  # opens on http://127.0.0.1:7860
