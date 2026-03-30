from fastapi import FastAPI
from google.adk.runners import InMemoryRunner
from .agent import root_agent


app = FastAPI()

runner = InMemoryRunner(agent=root_agent)

@app.post("/")
async def run_agent(request: dict):
    user_input = request.get("message", "")
    response = await runner.run(user_input)
    return {"response": response}