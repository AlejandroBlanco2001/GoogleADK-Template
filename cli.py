from pathlib import Path
import subprocess
from typing import Literal

import typer

app = typer.Typer()

ModelProvider = Literal["openai", "azure", "anthropic", "bedrock"]

mappings: dict[ModelProvider, list[str]] = {
    "openai": ["OPENAI_API_KEY"],
    "azure": ["AZURE_API_KEY", "AZURE_API_BASE", "AZURE_API_VERSION"],
    "anthropic": ["ANTHROPIC_API_KEY"],
    "bedrock": [
        "AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY",
        "AWS_REGION_NAME",
    ],
}


@app.command(
    name="create-agent-no-gcp",
    help="Create a new agent without using GCP.",
)
def create_agent_no_gcp(
    agent_name: str,
    model_provider: ModelProvider,
    model_name: str | None = None,
):
    """
    Calls 'uv run adk create {agent_name}' as a subprocess,
    manipulates the result and prints informative output.
    This function will create a new agent without using GCP.
    """
    command = ["uv", "run", "adk", "create", agent_name]

    try:
        subprocess.run(command, check=True)

        env_vars = mappings[model_provider]
        env_lines = [f"{var}=your_{var.lower()}_here" for var in env_vars]
        env_content = "\n".join(env_lines) + "\n"
        env_file = Path(agent_name) / ".env"
        env_file.write_text(env_content)
        vars_list = ", ".join(env_vars)

        typer.echo(f"\nCreated {env_file} with sample values for: {vars_list}")
        typer.echo(
            f"Agent '{agent_name}' created successfully"
            f" with '{model_provider}'."
        )

        subprocess.run(["uv", "add", "litellm"], check=True)

        model_name = (
            f"{model_provider}/{model_name}"
            if model_name
            else f"{model_provider}/model-name-here"
        )

        with open(Path(agent_name) / "agent.py") as f:
            content = f.read()
        content = content.replace(
            "model='<FILL_IN_MODEL>'", f"model=LiteLlm(model='{model_name}')"
        )
        content = content.replace(
            "from google.adk.agents.llm_agent import Agent",
            "from google.adk.agents.llm_agent import Agent\n"
            "from google.adk.models.lite_llm import LiteLlm",
        )
        with open(Path(agent_name) / "agent.py", "w") as f:
            f.write(content)
    except subprocess.CalledProcessError:
        typer.echo("An error occurred while creating the agent.", err=True)
        raise typer.Exit(code=1) from None


if __name__ == "__main__":
    app()
