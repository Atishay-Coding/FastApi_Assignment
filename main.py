from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List
import time

app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    print(f"📥 Incoming request: {request.method} {request.url}")

    response = await call_next(request)

    process_time = time.time() - start_time
    process_time_ms = round(process_time * 1000, 2)

    print(f"📤 Response status: {response.status_code} | Time taken: {process_time_ms} ms")

    return response




class Tea(BaseModel):
    id: int
    name: str
    origin: str

teas: List[Tea] = []


@app.get("/")
def read_root():
    return {"message": "Welcome to Tea House"}


@app.get("/teas")
def get_teas():
    return teas


@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return tea


@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return updated_tea
    return {"error": "Tea not found"}


@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted = teas.pop(index)
            return deleted
    return {"error": "Tea not found"}
