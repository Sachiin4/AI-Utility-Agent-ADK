import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from agents.agent import root_agent
from llm import runtime_config_summary


def _extract_text(event) -> str:
    if not getattr(event, "content", None) or not event.content.parts:
        return ""
    return "".join(part.text or "" for part in event.content.parts).strip()


async def run_cli():
    app_name = "ai_utility_agent_adk"
    user_id = "local_user"
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(app_name=app_name, user_id=user_id)
    runner = Runner(agent=root_agent, app_name=app_name, session_service=session_service)

    print("AI Utility Agent ADK (type 'exit' to quit)\n")
    print(f"Gemini config: {runtime_config_summary()}\n")

    while True:
        query = input("Enter your query: ").strip()
        if query.lower() in {"exit", "quit"}:
            print("Exiting...")
            break
        if not query:
            print("Please enter a valid query.\n")
            continue

        final_text = ""
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session.id,
            new_message=types.Content(
                role="user",
                parts=[types.Part.from_text(text=query)],
            ),
        ):
            text = _extract_text(event)
            if text:
                final_text = text

        print("\nResult:")
        print(final_text or "No response generated.")
        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    asyncio.run(run_cli())
