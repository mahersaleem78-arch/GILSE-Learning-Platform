"""Local task planner: model proposes, user approves; no arbitrary commands."""
import json
from llm import chat

ALLOWED = {"research", "draft", "analyze", "review", "ask"}

def plan(goal, facts):
    prompt = ("Create a task plan for this goal. Return ONLY JSON: "
              '{"steps":[{"kind":"research|draft|analyze|review|ask","detail":"..."}]}. '
              "At most 8 steps. Do not claim execution. Goal: " + goal)
    raw = chat(prompt, facts)
    try:
        obj = json.loads(raw)
        steps = obj["steps"]
        if not isinstance(steps, list) or not 1 <= len(steps) <= 8:
            raise ValueError("Invalid step count")
        for s in steps:
            if not isinstance(s, dict) or s.get("kind") not in ALLOWED or not isinstance(s.get("detail"), str) or not s["detail"].strip():
                raise ValueError("Invalid step")
        return {"goal": goal, "steps": steps, "status": "awaiting_approval"}
    except (ValueError, KeyError, TypeError) as exc:
        raise ValueError("Model returned an invalid plan; retry.") from exc

def execute_step(task, index, facts, approved=False):
    """Only generate text; external actions are deliberately unavailable."""
    if approved is not True:
        raise PermissionError("Explicit approval required")
    step = task["steps"][index]
    if step["kind"] not in ALLOWED:
        raise ValueError("Unsupported step")
    if step["kind"] == "research":
        raise RuntimeError("Live web research is not connected")
    return chat("Complete this step as a text draft only. Do not claim external actions. "
                + step["detail"], facts)
