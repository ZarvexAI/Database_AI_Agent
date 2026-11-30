# # technologies you write AIs in
# # Openai agent SDK
# # google ADK
# # CrewAI
from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner
import os
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv
load_dotenv()

gemini_api_key= os.getenv("Gemini_API_Key")
#only needed if not openai model


client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

class quiz(BaseModel):
      question: str
      options: List[str]
      answer: str

agent= Agent(
    name= "assistant",
    instructions= "your are a helpful assistant",
    model = OpenAIChatCompletionsModel(model="gemini-3.5-flash-lite", openai_client=client),
    output_type = quiz,
    )

while True:
    query=input("enter any query")
    result = Runner.run_sync(agent,query)
    print(result.final_output)


