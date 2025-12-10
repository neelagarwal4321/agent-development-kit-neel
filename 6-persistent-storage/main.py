import asyncio
from dotenv import load_dotenv

from google.adk.runners import Runner
from google.adk.sessions import DatabaseSessionService
from memory_agent.agent import memory_agent
from utils import call_agent_async


load_dotenv()

# Initializing Persistent Session Service
# using SQLite database for persistent storage
db_url = "sqlite:///./my_agent_data.db"
# DatabaseSessionService expects `db_url` (positional or keyword), not `database_url`.
session_service = DatabaseSessionService(db_url=db_url)


# Defining the initial state for the session
# This will only be used when creating a new session
initial_state = {
    "user_name":"Neel Agarwal",
    "reminders": []
}


async def main_async():
    # App and user identifiers (strings, not tuples)
    APP_NAME = "Memory Agent"
    USER_ID = "neel_agarwal"

    # Session Management
    # Checking for existing sessions for this user
    existing_sessions = session_service.list_sessions(
        app_name=APP_NAME,
        user_id=USER_ID
    )

    # `list_sessions` returns a ListSessionsResponse with a `sessions` list.
    # Guard against calling `len()` on the response object itself.
    if existing_sessions and len(existing_sessions.sessions) > 0:

        # Use the most recent session
        SESSION_ID = existing_sessions.sessions[0].id
        print(f"Continuing existing session: {SESSION_ID}")
        
    else:

        # Creating a new session with initial state
        new_session = session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            state=initial_state
        )
        SESSION_ID = new_session.id
        print(f"Created new session: {SESSION_ID}")

    # creating a runner with a memory agent
    runner = Runner(
        agent=memory_agent,
        app_name=APP_NAME,
        session_service=session_service
    )

    print("\nWelcome to the Memory Agent chat!")
    print("Your reminders will be remebered across conversations.")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    while True:

        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Ending the conversation. Your data has been saved in the database")
            break
    
        await call_agent_async(runner, USER_ID, SESSION_ID, user_input)


if __name__ == "__main__":
    asyncio.run(main_async())