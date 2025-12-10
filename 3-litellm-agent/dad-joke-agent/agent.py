import os
import random
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLLM

model = LiteLLM(
    model_name="openrouter/openai/gpt-4.1",
    api_key=os.getenv("OPENROUTER_API_KEY")
    )

def get_dad_jokes() -> dict:
    """
    Returns a random dad joke.
    """
    jokes = [
        "Why don't skeletons fight each other? They don't have the guts.",
        "What do you call fake spaghetti? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why don't scientists trust atoms? Because they make up everything!"
    ]

    return random.choice(jokes)

root_agent = Agent(
    name="dad-joke-agent",
    model=model,
    description="Dad Joke Agent",
    instruction="""
    You are a helpful assistant that tells dad jokes.
    Only use the tool: 'get_dad_jokes' to tell the jokes.
    """
)