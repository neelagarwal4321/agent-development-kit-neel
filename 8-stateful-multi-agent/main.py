import asyncio

from customer_service_agent.agent import customer_service_agent
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from utils import call_agent_async, add_user_query_to_history

load_dotenv()

# Initializing In-Memory Session Service
session_service = InMemorySessionService()

# Defining the initial state for the session
initial_state = {
    "user_name": "Neel Agarwal",
    "purchased_courses": [],
    "interaction_history": []
}

async def main_async():

    # Setting up the constants
    APP_NAME="Customer Service Agent"
    USER_ID="neel_agarwal"

    # Creating a new session with initial state
    new_session = session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        state=initial_state
    )
    SESSION_ID = new_session.id
    print(f"Created new session: {SESSION_ID}")

    # creating a runner with a customer service agent
    runner = Runner(
        agent=customer_service_agent,
        app_name=APP_NAME,
        session_service=session_service
    )

    print("\nWelcome to the Customer Service Chat!")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    while True:

        # Get user input
        user_input = input("You: ")

        # check if user wants to exit
        if user_input.lower() in ["exit", "quit"]:
            print("Ending the conversation.")
            break

        # update interaction history with user query (include APP_NAME)
        add_user_query_to_history(
            session_service, APP_NAME, USER_ID, SESSION_ID, user_input
        )

        # Process the user query through the agent
        await call_agent_async(
            runner, USER_ID, SESSION_ID, user_input
        )


    final_session = session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID
    )

    print("\nFinal Session State:")
    for key, value in final_session.state.items():
        print(f"{key}: {value}")


def main():
    """Entry point for the application."""
    asyncio.run(main_async())


if __name__ == "__main__":
    main()