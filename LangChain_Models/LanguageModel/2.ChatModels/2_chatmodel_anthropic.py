from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

ChatAnthropic(model='claude-3-5-sonnet-2024')