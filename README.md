# Agentic AI Dev Team

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Backend-black)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-green)
![Llama 3](https://img.shields.io/badge/Model-Llama%203-orange)
![Status](https://img.shields.io/badge/Status-Active%20Development-purple)

Agentic AI Dev Team is a local AI coding assistant built with Flask, Ollama, and Llama 3. It provides a modern dark-mode dashboard where users can submit software tasks and receive structured implementation plans from a Planner Agent.

The project is designed as a clean foundation for a larger multi-agent development system with future agents for coding, reviewing, testing, and full project generation.

---

## Overview

This application connects a Flask backend to a locally running Ollama instance. When a user submits a coding task through the dashboard, the backend sends the task to a Planner Agent. The Planner Agent builds a structured prompt, calls Llama 3 through Ollama, and returns a step-by-step plan to the frontend.

The frontend is built with vanilla HTML, CSS, and JavaScript. It uses a polished AI dashboard interface with dark mode, glassmorphism panels, soft gradients, glowing accents, responsive layout, and a focused planner workflow.

---

## Key Features

| Feature | Description |
| --- | --- |
| Planner Agent | Converts coding tasks into structured implementation plans |
| Local LLM Runtime | Uses Ollama locally at `http://localhost:11434` |
| Llama 3 Integration | Sends prompts to the `llama3` model |
| Flask API | Provides a simple `POST /run` endpoint |
| Modern Dashboard | Dark, responsive AI SaaS-style interface |
| Vanilla Frontend | Uses plain HTML, CSS, and JavaScript with no frontend framework |
| Expandable Structure | Organized for future coder, reviewer, and tester agents |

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

1. The user enters a coding task in the dashboard.
2. `static/app.js` sends the task to `POST /run`.
3. `server.py` validates the task.
4. `agents/planner.py` creates the planner prompt.
5. `llm.py` sends the prompt to Ollama.
6. Ollama runs Llama 3 and returns a response.
7. The generated plan is displayed in the output panel.

---

## Screenshots

Add screenshots after capturing the running app.

```md
![Dashboard](screenshots/dashboard.png)
![Planner Output](screenshots/planner-output.png)
```

---

## Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Flask |
| Agent Logic | Python modules |
| LLM Runtime | Ollama |
| Model | Llama 3 |
| Frontend | HTML, CSS, JavaScript |
| Styling | Custom CSS, dark mode, glassmorphism |
| HTTP Client | requests |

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
|-- static/
|   |-- style.css
|   `-- app.js
|-- requirements.txt
`-- README.md
```

| File | Purpose |
| --- | --- |
| `server.py` | Defines the Flask app and `/run` API route |
| `llm.py` | Handles requests to the local Ollama API |
| `agents/planner.py` | Contains the Planner Agent prompt logic |
| `templates/index.html` | Defines the dashboard HTML structure |
| `static/style.css` | Contains the full dashboard design system |
| `static/app.js` | Handles frontend form submission and loading state |
| `requirements.txt` | Lists Python dependencies |

---

## Installation

Install Python dependencies from the project folder:

```bash
pip install -r requirements.txt
```

If your system uses Python 3 commands explicitly:

```bash
pip3 install -r requirements.txt
```

---

## Ollama Setup

Install Ollama from:

```text
https://ollama.com
```

Start Llama 3:

```bash
ollama run llama3
```

The app expects Ollama to be available at:

```text
http://localhost:11434
```

---

## Running the App

Start the Flask server:

```bash
python3 server.py
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

Enter a coding task and select **Run Planner Agent**. The generated plan will appear in the Planner Output panel.

---

## API Reference

### `POST /run`

Accepts a coding task and returns a generated planner response.

Request:

```json
{
  "task": "Build a Flask todo API"
}
```

Success response:

```json
{
  "plan": "1. Define the API routes..."
}
```

Validation response:

```json
{
  "error": "Please enter a task."
}
```

---

## Example Prompts

```text
Build a Flask todo API
```

```text
Create a weather dashboard
```

```text
Build a calculator app
```

---

## Roadmap

| Status | Item |
| --- | --- |
| Complete | Flask backend |
| Complete | Ollama integration |
| Complete | Llama 3 planner calls |
| Complete | Planner Agent |
| Complete | Modern dashboard UI |
| Planned | Coder Agent |
| Planned | Reviewer Agent |
| Planned | Tester Agent |
| Planned | Agent activity history |
| Planned | Autonomous plan-code-review loops |
| Planned | Full project generation |

---

## Future Improvements

- Add a Coder Agent that generates implementation files
- Add a Reviewer Agent that checks generated code for issues
- Add a Tester Agent that proposes and creates tests
- Add saved task history and previous planner outputs
- Add support for selecting different Ollama models
- Add autonomous loops for planning, coding, reviewing, and revising
- Add full project generation from a single prompt

---

## Contributing

Contributions are welcome. For larger changes, open an issue or describe the proposed update before submitting a pull request.

Suggested workflow:

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes locally.
4. Submit a pull request with a clear summary.

---

## License

This project is available for learning, experimentation, and portfolio use.

A formal license can be added in a future version.
