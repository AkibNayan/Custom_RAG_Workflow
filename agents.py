from langchain.agents import create_agent
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from tools import get_latest_news

load_dotenv()
groq_key = os.getenv("GROQ_API_KEY")

agent = create_agent(
    model=ChatGroq(model="llama-3.3-70b-versatile", api_key=groq_key),
    tools=[get_latest_news],
)
