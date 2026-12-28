import asyncio
import json
import pathlib
import time

from agent import ask

lines = (pathlib.Path(__file__).parent / "tasks.jsonl").read_text(encoding="utf-8").splitlines()
tasks = [json.loads(line) for line in lines if line.strip()]

right_tool = right_answer = 0
for task in tasks:
    answer, used = asyncio.run(ask(task["question"]))
    tool_ok = task["tool"] in used
    answer_ok = task["expect"].lower() in (answer or "").lower()
    right_tool += tool_ok
    right_answer += answer_ok
    print(f"tool={tool_ok} answer={answer_ok} | {task['question']}\n    {answer}\n")
    time.sleep(10)  # stay under the free-tier rate limit

print(f"Right tool: {right_tool}/{len(tasks)}")
print(f"Right answer: {right_answer}/{len(tasks)}")