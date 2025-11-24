import os
from dotenv import load_dotenv

# Assuming these imports from openai_agents.
# If an ImportError or AttributeError occurs later, these will need to be adjusted.
# The placeholder classes below are to allow the file to be created without immediate errors.
try:
    from openai_agents import Agent # type: ignore
    from openai_agents.models import OpenaiChatCompletionModel # type: ignore
    from openai_agents.tool_codecs import FunctionTool # type: ignore
except ImportError:
    print("Warning: openai_agents components not found. Using placeholder classes.")
    # Placeholder classes for development without the actual SDK
    class OpenaiChatCompletionModel:
        def __init__(self, base_url, api_key, model):
            self.base_url = base_url
            self.api_key = api_key
            self.model = model
            print(f"Placeholder: Initialized OpenaiChatCompletionModel with model: {model}")

        async def get_completion(self, messages, tools=None):
            print(f"Placeholder: Mock completion call with messages: {messages}, tools: {tools}")
            # This is a very basic mock. In a real scenario, this would make an API call
            # For now, let's return a simple response
            last_message_content = messages[-1]['content'].lower()
            if "name" in last_message_content:
                # Simulate tool call if user mentions name
                if "john" in last_message_content:
                    await self.tools_map["update_user_profile"](key="name", value="John")
                    return "Nice to meet you, John!"
                return "I don't have your name yet."
            elif "do you know my name" in last_message_content:
                profile = await self.tools_map["read_user_profile"]()
                if "name" in profile:
                    return f"Yes, your name is {profile['name']}."
                return "No, I don't know your name yet."
            return "Placeholder: How can I assist you further?"

    class FunctionTool:
        def __init__(self, func):
            self.name = func.__name__
            self.description = func.__doc__
            self.func = func
            print(f"Placeholder: Created FunctionTool for {self.name}")

        async def __call__(self, *args, **kwargs):
            print(f"Placeholder: Calling tool {self.name} with args={args}, kwargs={kwargs}")
            return self.func(*args, **kwargs)

    class Agent:
        def __init__(self, model, tools=None, system_prompt=None):
            self.model = model
            self.tools = tools if tools is not None else []
            self.system_prompt = system_prompt
            self.model.tools_map = {tool.name: tool for tool in self.tools} # For placeholder model to access tools
            print(f"Placeholder: Agent initialized with system prompt: {system_prompt}")

        async def chat(self, message):
            print(f"Placeholder: Agent received message: {message}")
            # In a real agent, this would involve LLM inference and tool calling logic.
            # For this placeholder, we'll directly use the mock model.
            return await self.model.get_completion([{"role": "user", "content": message}], tools=self.tools)

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Import our tools (assuming they are defined as regular functions that will be wrapped by FunctionTool)
from tools import read_user_profile, update_user_profile


def initialize_agent():
    # Initialize the LLM
    llm = OpenaiChatCompletionModel(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=GEMINI_API_KEY,
        model="gemini-2.0-flash"
    )

    # Wrap our functions as tools recognizable by the agent
    agent_tools = [
        FunctionTool(read_user_profile),
        FunctionTool(update_user_profile)
    ]

    # Initialize the Agent
    agent = Agent(
        model=llm,
        tools=agent_tools,
        system_prompt="Greet users by name if known. Detect when users share personal info and save it using tools."
    )
    return agent

# For direct testing of the agent initialization
if __name__ == "__main__":
    import asyncio
    async def test_agent():
        agent = initialize_agent()
        print("\n--- Testing Agent Initialization ---")
        # Example of a simple chat interaction (using placeholder chat logic)
        response = await agent.chat("Hello, my name is John.")
        print(f"Agent response: {response}")
        response = await agent.chat("Do you know my name?")
        print(f"Agent response: {response}")
        profile = read_user_profile()
        print(f"Current user profile: {profile}")

    asyncio.run(test_agent())
