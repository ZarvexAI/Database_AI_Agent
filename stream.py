from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner
import os
import asyncio
import datetime
from openai.types.responses import ResponseTextDeltaEvent
from dotenv import load_dotenv
load_dotenv()

gemini_api_key= os.getenv("Gemini_API_Key")

client = AsyncOpenAI(
    api_key=os.getenv("Gemini_API_Key"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",)

today = datetime.datetime.now().strftime("%A, %B %d, %Y")


agent= Agent(
    name = "StreamAgent",
    instructions = f"you are a simple chatbot who gives its response in a stream. Today is {today}.",
    model = OpenAIChatCompletionsModel(model="gemini-3.5-flash-lite", openai_client=client),
)

async def main():
        while True:
            query=input("enter your query")
            result=Runner.run_streamed(agent,query)
            async for event in result.stream_events():
                if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                        print(event.data.delta)

asyncio.run(main())