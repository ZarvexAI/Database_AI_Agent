from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner
import os
from config.db_connection import db_connection, db_close
from instructions.Student_instructions import student_instructions
from tools.Student_tools import create_student, get_student, update_student, get_ALL_student, delete_student
from dotenv import load_dotenv
load_dotenv()


client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

agent= Agent(
    name= "student_management_assistant",
    instructions=student_instructions,
    model = OpenAIChatCompletionsModel(model="gemini-3.5-flash-lite", openai_client=client),
    tools=[create_student, get_student, update_student, get_ALL_student, delete_student]
    )


db_connection()
history = []

while True:

    print("Whats one the mind?\nEnter exit if youre done")
    query=input("You:")
    if query== "exit":
        db_close()
        break
    history.append({"role":"user","content":query})
    result = Runner.run_sync(agent,history)
    print(result.final_output)
    history = result.to_input_list()

