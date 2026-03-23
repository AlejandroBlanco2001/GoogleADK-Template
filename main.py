from pathlib import Path

from google.adk.cli.fast_api import get_fast_api_app

from config import Settings

AGENT_DIR = str(Path(__file__).parent / "agents")

settings = Settings()

app = get_fast_api_app(
    agents_dir=AGENT_DIR,
    web=settings.is_web_allowed,
)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=settings.port)
