from typing import List
from smolagents import InferenceClientModel, CodeAgent, Tool
from src.config import Config


def create_agent(tools: List[Tool], config: Config) -> CodeAgent:
    """ Create agent """

    model = InferenceClientModel(
        model_id=config.MODEL_OPTIONS,
        token=config.HF_TOKEN,
    )

    agent = CodeAgent(
        tools=tools,
        model=model,
        max_steps=config.MAX_STEPS,
        verbosity_level=config.VERBOSITY_LEVEL,
    )

    return agent

