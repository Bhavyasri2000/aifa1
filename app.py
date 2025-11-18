from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import os
import datetime

app = FastAPI(title="AI Feature Impact Analyzer (AIFA)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class FeatureRequest(BaseModel):
    text: str


def call_llm(prompt: str) -> str:
    """
    Calls the local LLM (Llama 3 via Ollama) and returns the output text.
    """
    result = subprocess.run(
        ["ollama", "run", "llama3.2:3b"],
        input=prompt.encode("utf-8"),
        capture_output=True
    )

    if result.returncode != 0:
        # If LLM call fails, return the error for debugging
        return "Error from LLM:\n" + result.stderr.decode("utf-8")

    return result.stdout.decode("utf-8")


def load_prompt(feature_text: str) -> str:
    """
    Loads the architecture prompt template and injects the feature text.
    """
    with open("prompts/architecture_prompt.txt", "r", encoding="utf-8") as f:
        template = f.read()

    prompt = template.replace("{{feature}}", feature_text)
    return prompt


def save_analysis(feature_text: str, analysis: str) -> str:
    """
    Saves the feature and AI analysis into a timestamped Markdown file.
    """
    os.makedirs("outputs", exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/impact_{timestamp}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("# Feature Impact Analysis\n\n")
        f.write("## Feature Request\n\n")
        f.write(feature_text + "\n\n")
        f.write("## AI Analysis\n\n")
        f.write(analysis)

    return filename


@app.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "AI Feature Impact Analyzer is running"
    }


@app.post("/analyze")
def analyze_feature(request: FeatureRequest):
    """
    Main endpoint: accepts a feature description and returns impact analysis.
    """
    prompt = load_prompt(request.text)
    analysis = call_llm(prompt)
    saved_path = save_analysis(request.text, analysis)

    return {
        "feature": request.text,
        "impact_analysis": analysis,
        "saved_to": saved_path
    }

