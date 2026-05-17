from llm import call_ollama


def run_planner(task):
    prompt = f"""
You are a planner agent. Break this coding task into clear steps.

Task:
{task}

Return a beginner-friendly step-by-step plan.
"""
    return call_ollama(prompt)
