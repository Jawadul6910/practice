from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Marks(BaseModel):
    name: str
    mark: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/grade")
def grade(data: Marks):
    result = "pass" if data.mark >= 40 else "fail"
    return {"name": data.name, "result": result}
