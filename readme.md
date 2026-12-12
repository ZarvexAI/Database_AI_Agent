# Student Management AI Agent

A command-line AI agent that manages student records in MongoDB using plain English. Instead of writing queries or filling forms, you just type what you want, like *"get all students"* or *"update student ali@gmail.com: new name Ali, course python, age 20"*, and the agent calls the right database function for you.

Built with the **OpenAI Agents SDK**, **Google Gemini**, and **MongoDB**.

## Features

- **Create** a new student (name, email, course, age)
- **Read** one student by email, or list all students
- **Update** a student's details
- **Delete** a student
- **Conversation memory**: the agent remembers earlier messages in the session
- **Input normalization**: emails, names and courses are stored lowercase and trimmed
- **Duplicate protection**: unique email check with clear error messages

## Tech Stack

| Part | Tool |
|------|------|
| Agent framework | OpenAI Agents SDK (`openai-agents`) |
| LLM | Google Gemini (via OpenAI-compatible endpoint) |
| Database | MongoDB (`pymongo`) |
| Dependency management | Poetry |
| Language | Python |

## Project Structure

```
DataBase_Agent/
├── main.py                        # Entry point: agent setup and chat loop
├── config/
│   └── db_connection.py           # MongoDB connection and student_collection
├── instructions/
│   └── Student_instructions.py    # System prompt for the agent
├── tools/
│   └── Student_tools.py           # CRUD functions exposed as agent tools
├── .env                           # API keys (not committed)
└── pyproject.toml
```

## How It Works

1. You type a request in the terminal.
2. The agent (Gemini) decides which tool to call: `create_student`, `get_student`, `get_ALL_student`, `update_student` or `delete_student`.
3. The tool runs the MongoDB operation and returns the result.
4. The agent replies to you in natural language.

The full conversation (including tool calls) is passed back to the agent on every turn with `result.to_input_list()`, which is what gives it memory.

## Getting Started

### Prerequisites

- Python 3.10+
- [Poetry](https://python-poetry.org/)
- A MongoDB database (local or [MongoDB Atlas](https://www.mongodb.com/atlas))
- A [Google Gemini API key](https://aistudio.google.com/)

### Installation

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
poetry install
```

### Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
MONGO_URI=your_mongodb_connection_string
```

> Use the variable names that your `config/db_connection.py` actually reads. Never commit your `.env` file.

### Run

```bash
poetry run python main.py
```

Type `exit` to quit.

## Example Usage

```
You: create student ali@gmail.com, name Ali, course python, age 21
Agent: Student created successfully.

You: get all students
Agent: Here are the 3 students in the database...

You: update student ali@gmail.com: new email ali.khan@gmail.com, name Ali Khan, course agentic ai, age 22
Agent: Student updated.

You: delete student ali.khan@gmail.com
Agent: Student deleted.
```

## Available Tools

| Tool | Description |
|------|-------------|
| `create_student` | Add a new student (email must be unique) |
| `get_student` | Find a student by email |
| `get_ALL_student` | Return every student record |
| `update_student` | Update a student's email, name, course and age |
| `delete_student` | Remove a student by email |

## Notes

- Emails, names and courses are saved in lowercase, so lookups are case-insensitive.
- Tool functions always **return** their result or error message (never `print`) so the agent can read them.
- If you see the message `OPENAI_API_KEY is not set, skipping trace export`, it is harmless. It only means tracing to OpenAI is disabled.

## Future Improvements

- Search and filter students by course or age
- Input validation (email format, age range)
- Confirmation step only before deletes
- Web or chat UI

## License

MIT
