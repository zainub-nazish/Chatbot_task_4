import chainlit as cl
from agent import initialize_agent

# Global agent instance
chatbot_agent = None

@cl.on_chat_start
async def start():
    """
    This function is called once at the beginning of a new chat session.
    It initializes the agent and sends a static welcome message.
    """
    global chatbot_agent
    chatbot_agent = initialize_agent()

    # Display the static welcome message
    await cl.Message(content="Hello, how can I assist you today?").send()

@cl.on_message
async def main(message: cl.Message):
    """
    This function is called every time a user sends a message.
    It passes the user's message to the agent and sends the agent's response back to the UI.
    """
    # The actual openai-agents SDK might return a different type of response object.
    # This assumes it returns a string or an object that can be directly passed to cl.Message.
    response = await chatbot_agent.chat(message.content)

    # If the response is a string, send it directly.
    # If it's a more complex object, you might need to extract the content.
    await cl.Message(content=str(response)).send()

    # Placeholder for displaying tool outputs in Chainlit UI.
    # In a real scenario with the actual SDK, you would parse the agent's response
    # to detect if a tool was called and then display the tool's name and its output.
    # For now, if the placeholder agent's response indicates a tool call,
    # we'll display a generic message.
    if "Placeholder: Calling tool" in str(response): # This is a very weak heuristic based on my placeholder Agent
        await cl.Message(content="DEBUG: Agent performed a tool call (details in console if actual SDK was available).").send()

    print(f"Agent processed message: '{message.content}'")
