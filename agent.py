from google.adk.agents import Agent

root_agent = Agent(
    name="stateless_agent",
    model="groq/llama-3.1-8b-instant",
    instruction="Answer the user's question clearly."
)
