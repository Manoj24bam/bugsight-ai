import base64
import json
from app.config import get_nebius_client, NEMOTRON_MODEL

SYSTEM_PROMPT = """You are BugSight AI, a senior QA and software engineer.
Analyze the provided UI screenshot (and optional error logs) and return ONLY valid JSON with these exact keys:
{
  "title": "Short, clear GitHub issue title",
  "severity": "Critical | High | Medium | Low",
  "summary": "2-3 sentence summary of what is broken visually or functionally",
  "reproduction_steps": ["Step 1...", "Step 2...", "Step 3..."],
  "root_cause_hypothesis": "Likely technical cause based on UI state and logs",
  "search_query": "Best short web search query to find a fix for this error",
  "suggested_fix": "Actionable code or UI fix recommendation"
}
Do not wrap the JSON in markdown code fences."""


def analyze_bug_screenshot(image_bytes: bytes, mime_type: str, error_logs: str = "") -> dict:
    client = get_nebius_client()
    b64_image = base64.b64encode(image_bytes).decode("utf-8")
    data_url = f"data:{mime_type};base64,{b64_image}"

    user_text = "Analyze this bug screenshot and generate a structured bug triage report."
    if error_logs.strip():
        user_text += f"\n\nConsole / Error Logs:\n{error_logs.strip()}"

    response = client.chat.completions.create(
        model=NEMOTRON_MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": user_text},
                    {"type": "image_url", "image_url": {"url": data_url}},
                ],
            },
        ],
    )

    raw_output = response.choices[0].message.content.strip()

    if raw_output.startswith("```"):
        raw_output = raw_output.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    return json.loads(raw_output)
