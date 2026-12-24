from google.adk.agents import Agent
from google.adk.tools import ToolContext

def start_quiz(topic: str, tool_context: ToolContext):
    """Start a new quiz. Call this before asking the first question.

    Args:
        topic: The subject of the quiz, such as 'photosynthesis'.
    """
    tool_context.state["topic"] = topic
    tool_context.state["asked"] = 0
    tool_context.state["score"] = 0
    return {"status": "started", "topic": topic}


def record_answer(correct: bool, tool_context: ToolContext):
    """Record whether the user answered correctly. Call once after each answer.

    Args:
        correct: True if the answer was right, False if it was wrong.
    """
    asked = tool_context.state.get("asked", 0) + 1
    score = tool_context.state.get("score", 0)
    if correct:
        score = score + 1
    tool_context.state["asked"] = asked
    tool_context.state["score"] = score
    return {"asked": asked, "score": score}

root_agent = Agent(
    name="quiz_tutor",
    model="gemini-helium",
    description="A tutor that quizzes you and keeps score.",
    instruction="You are a friendly study tutor. When the user gives you a topic, call start_quiz, then ask 5 questions about it, one at a time. After each answer, call record_answer, then say whether it was right and explain why in one sentence. After the 5th answer, tell the user their score, using the numbers record_answer gave you.""",
    tools=[record_answer, start_quiz],
)