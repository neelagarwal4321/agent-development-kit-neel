import uuid
from google.adk.agents import Agent
from dotenv import load_dotenv

from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

from question_answering_agent.agent import question_answering_agent

load_dotenv()

# defining the session service
session_service = InMemorySessionService()

# Define the initial state for the session
initial_state = {
    "user_name":"Neel Agarwal",
    "user_preference":"""
    I like to play Football, badminton and the guitar.
    My favourite genres of music are rock and pop.
    I enjoy reading science fiction and fantasy novels.
    I prefer outdoor activities and love traveling to new places.
    """
}
    
# initialising variables
APP_NAME = "Neel Bot"
USER_ID = "neel_agarwal"
SESSION_ID = str(uuid.uuid4())

# Creating a stateful session
stateful_session = session_service.create_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=SESSION_ID,
    state=initial_state
)
print("==CREATED NEW SESSION===")

# creating the runner i.e. "agent + session service"
runner = Runner(
    agent=question_answering_agent,
    app_name=APP_NAME,
    session_service=session_service
)

# providind a new message to the agent within the session
new_message = types.Content(
    role="user", parts=[types.Part(text="What is Neel's fav genres?")]
)

# Executing the runner to process the new message within the session
for event in runner.run(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=new_message
):
    # fetching the values from the session about the final response from the runner
    if event.is_final_response():
        if event.content and event.content.parts:
            print(f"final response: {event.content.parts[0].text}")


print("===SESSION STATE AFTER RUN===")
session = session_service.get_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=SESSION_ID
)

print("===FINAL SESSION STATE===")
for key, value in session.state.items():
    print(f"{key}: {value}")