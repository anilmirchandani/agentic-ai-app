# Agentic AI Dev Team

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-green)
![Llama 3](https://img.shields.io/badge/Model-Llama%203-orange)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

Agentic AI Dev Team is a Flask web application that connects to a local Ollama server running Llama 3. The app uses a planner agent to turn software development tasks into clear, step-by-step implementation plans through a simple browser interface.

Resume description: Built a local agentic AI coding assistant with Python, Flask, Ollama, and Llama 3 that converts software tasks into structured implementation plans.

---

## Overview

This project demonstrates the foundation of a multi-agent AI development assistant. The current version includes a planner agent that receives a coding task from the web interface, sends a structured prompt to Llama 3 through Ollama, and returns a planning response to the user.

The project is intentionally simple and beginner-friendly, while still following a clean structure that can be expanded into a larger agent system.

---

## Features

- Planner agent for breaking coding tasks into steps
- Flask backend with a JSON API
- Local LLM integration through Ollama
- Llama 3 model support
- Simple HTML, CSS, and JavaScript frontend
- Clear project structure for future agent expansion

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| AI Runtime | Ollama |
| Model | Llama 3 |
| HTTP Client | requests |

---

## Architecture

```text
Frontend
  |
  v
Flask Backend
  |
  v
Agent System
  |
  v
Ollama API
  |
  v
Llama 3
```

### Request Flow

1. The user enters a coding task in the web interface.
2. The frontend sends the task to the Flask backend.
3. Flask passes the task to the planner agent.
4. The planner agent builds a prompt for Llama 3.
5. The prompt is sent to the local Ollama API.
6. Ollama returns the generated plan.
7. The frontend displays the plan to the user.

---

## Screenshots

### Home Page

Screenshot placeholder:

```md
![Home Page](screenshots/home.png)
```

### Planner Output

Screenshot placeholder:

```md
![Planner Output](screenshots/planner-output.png)
```

---

## Installation

### 1. Install Ollama

Download and install Ollama:

```text
https://ollama.com
```

After installation, make sure Ollama is running locally.

### 2. Run Llama 3

Start Llama 3 with Ollama:

```bash
ollama run llama3
```

The first run may take a few minutes while the model downloads.

### 3. Install Python Dependencies

From the project directory, run:

```bash
pip install -r requirements.txt
```

On some systems, use:

```bash
pip3 install -r requirements.txt
```

### 4. Start the Flask Server

Run:

```bash
python3 server.py
```

Open the app at:

```text
http://127.0.0.1:5000
```

---

## Usage

1. Start Ollama:

```bash
ollama run llama3
```

2. Start the Flask app:

```bash
python3 server.py
```

3. Open the app in your browser:

```text
http://127.0.0.1:5000
```

4. Enter a coding task and select **Run**.

5. Review the generated implementation plan.

---

## Example Prompts

```text
Build a todo API using Flask
```

```text
Create a weather dashboard
```

```text
Build a calculator app
```

---

## Project Structure

```text
agentic-ai-app/
|-- server.py
|-- llm.py
|-- agents/
|   |-- __init__.py
|   `-- planner.py
|-- templates/
|   `-- index.html
|-- requirements.txt
`-- README.md
```

| File | Purpose |
| --- | --- |
| `server.py` | Defines the Flask app and API routes |
| `llm.py` | Handles requests to the local Ollama API |
| `agents/planner.py` | Contains the planner agent logic |
| `templates/index.html` | Provides the browser interface |
| `requirements.txt` | Lists Python dependencies |

---

## API

### `POST /run`

Accepts a task and returns a generated plan.

Request:

```json
{
  "task": "Build a todo API using Flask"
}
```

Response:

```json
{
  "plan": "1. Set up a Flask project..."
}
```

---

## Roadmap

| Status | Item |
| --- | --- |
| Complete | Flask backend |
| Complete | Ollama integration |
| Complete | Planner agent |
| Complete | Browser interface |
| Planned | Coder agent |
| Planned | Reviewer agent |
| Planned | Tester agent |
| Planned | Multi-agent task handoff |
| Planned | Project file generation |

---

## Future Plans

- Add a coder agent to generate implementation code
- Add a reviewer agent to review generated code
- Add a tester agent to suggest and generate tests
- Add autonomous loops for planning, coding, reviewing, and revising
- Add project generation for complete starter applications
- Add support for saving generated plans and outputs
- Improve the user interface with agent activity logs
- Support multiple local models

---

## License

This project is available for learning, experimentation, and portfolio use.

A formal license such as MIT can be added in a future version.
