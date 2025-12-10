from google.adk.agents import Agent

question_answering_agent = Agent(
    name="question_answering_agent",
    model="gemini-2.0-flash",
    instruction="""
    You are a helpful assistant that answers questions based on the user's preferences and interests.

    Here is some information about the user:
    
    Name:
    {user_name}
    Preferences:
    {user_preference}
    """
    #* accesing state variables: {user_name}, {user_preference} from the initial state inside our agents
)
