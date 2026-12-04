# # technologies you write AIs in
# # Openai agent SDK
# # google ADK
# # CrewAI
from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner
import os
from instructions.calculator_instructions import calculator_ins
from tools.calculations_tools import add_numbers, subtract_numbers, multiply_numbers, divide_numbers
from dotenv import load_dotenv
load_dotenv()

gemini_api_key= os.getenv("Gemini_API_Key")

client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)



agent= Agent(
    name= "Calculator_assistant",
    instructions=calculator_ins,
    model = OpenAIChatCompletionsModel(model="gemini-3.5-flash-lite", openai_client=client),
    tools=[add_numbers,subtract_numbers,multiply_numbers,divide_numbers]
    )

while True:
    query=input("enter any query")
    result = Runner.run_sync(agent,query)
    print(result.final_output)


