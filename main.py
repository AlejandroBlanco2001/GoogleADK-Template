from pathlib import Path

from google.adk.cli.fast_api import get_fast_api_app

from config import Settings

AGENT_DIR = str(Path(__file__).parent / "agents")

settings = Settings()

app = get_fast_api_app(
    agents_dir=AGENT_DIR,
    web=settings.is_web_allowed,
    trace_to_cloud=settings.is_google_cloud_trace_enabled,
)

if settings.is_production:
    _DOC_PATHS = {"/docs", "/redoc", "/openapi.json"}
    app.routes[:] = [
        r for r in app.routes if getattr(r, "path", None) not in _DOC_PATHS
    ]

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=settings.port)
