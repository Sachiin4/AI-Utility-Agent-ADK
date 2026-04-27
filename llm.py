import hashlib
import os
from pathlib import Path
from datetime import date

from dotenv import load_dotenv
from google import genai
from google.genai import types

PROJECT_DIR = Path(__file__).resolve().parent
load_dotenv(PROJECT_DIR / ".env", override=True)

API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError(
        "Set GOOGLE_API_KEY or GEMINI_API_KEY in ai-utility-agent-adk/.env "
        "or the environment."
    )

os.environ["GOOGLE_API_KEY"] = API_KEY
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "FALSE")

MODEL = os.getenv("MODEL", "gemini-flash-latest")
CURRENT_DATE = date.today().strftime("%B %d, %Y")
client = genai.Client(api_key=API_KEY)
RETRY_CONFIG = types.GenerateContentConfig(
    temperature=0.1,
    top_p=0.8,
    http_options=types.HttpOptions(
        retryOptions=types.HttpRetryOptions(
            attempts=5,
            initialDelay=2,
            maxDelay=30,
            httpStatusCodes=[429, 500, 503, 504],
        )
    )
)


def runtime_config_summary() -> str:
    key_hash = hashlib.sha256(API_KEY.encode("utf-8")).hexdigest()[:10]
    return (
        f"MODEL={MODEL}, GOOGLE_API_KEY_HASH={key_hash}, "
        f"GOOGLE_GENAI_USE_VERTEXAI={os.getenv('GOOGLE_GENAI_USE_VERTEXAI')}"
    )


def _is_resource_exhausted(error: Exception) -> bool:
    message = str(error)
    return "429" in message or "RESOURCE_EXHAUSTED" in message


def _quota_error_message() -> str:
    return (
        "The Gemini API quota or rate limit is currently exhausted. Please wait a "
        "minute and retry."
    )


def generate_response(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=RETRY_CONFIG,
        )
        return (response.text or "").strip()
    except Exception as error:
        if _is_resource_exhausted(error):
            return _quota_error_message()
        raise


def _extract_grounding_sources(response) -> list[str]:
    sources: list[str] = []
    candidates = getattr(response, "candidates", None) or []
    for candidate in candidates:
        metadata = getattr(candidate, "grounding_metadata", None)
        chunks = getattr(metadata, "grounding_chunks", None) if metadata else None
        for chunk in chunks or []:
            web = getattr(chunk, "web", None)
            uri = getattr(web, "uri", None) if web else None
            title = getattr(web, "title", None) if web else None
            if not uri:
                continue
            label = f"{title}: {uri}" if title else uri
            if label not in sources:
                sources.append(label)
    return sources


def generate_web_grounded_response(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearch())],
                temperature=0.1,
                top_p=0.8,
                http_options=RETRY_CONFIG.http_options,
            ),
        )
    except Exception as error:
        if _is_resource_exhausted(error):
            return _quota_error_message()
        raise
    text = (response.text or "").strip()
    sources = _extract_grounding_sources(response)
    if sources:
        source_lines = "\n".join(f"- {source}" for source in sources[:8])
        text = f"{text}\n\nGrounding Sources:\n{source_lines}"
    elif text:
        text = (
            f"{text}\n\nGrounding Sources:\n"
            "- No grounding source metadata was returned. Treat this answer as unverified."
        )
    return text
