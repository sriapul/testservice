import json
import logging
from asyncio import all_tasks
from contextlib import asynccontextmanager
from typing import List

from fastapi import FastAPI, Depends, HTTPException
from redis.asyncio import Redis
from sqlmodel import Session, select

from src.taskservice.db import init_db, get_session
from src.taskservice.models import Task
from src.taskservice.redis_cli import get_redis_cli

logging.basicConfig(level=logging.DEBUG)

@asynccontextmanager
async def lifespan(app:FastAPI):
    logging.info("Before starting the app")
    init_db()
    yield
app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"status" : "Running"}

@app.post('/task', response_model=Task)
async def create(task:Task, session:Session = Depends(get_session)):
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@app.get('/task/{id}', response_model=Task)
async def get_task(id:int, session:Session = Depends(get_session)):
    task = session.get(Task,id)
    if not task:
        raise HTTPException(status_code=400, detail=f"Task id {id} not found")
    return task

@app.get('/tasks', response_model=List[Task])
async def get_task(session:Session = Depends(get_session),
             r_cli : Redis = Depends(get_redis_cli)):
    cached = await r_cli.get("prod:all_task")
    if cached:
        return [Task(**item) for item in json.loads(cached)]
    task_list = session.exec(select(Task)).all()
    if not task_list:
        raise HTTPException(status_code=404, detail="No tasks found")
    task_json = json.dumps([t.model_dump() for t in task_list])
    await r_cli.set("prod:all_task", task_json)
    return task_list

@app.put('/task', response_model=Task)
async def update(task:Task,
           session:Session = Depends(get_session),
           r_cli : Redis = Depends(get_redis_cli)):
    task_to_update = session.get(Task, task.id)
    if not task_to_update:
        raise HTTPException(status_code=404, detail=f"Task id {task.id} not found")

    task_to_update.status = task.status
    session.add(task_to_update)
    session.commit()
    session.refresh(task_to_update)
    return task_to_update

@app.delete('/task/{id}')
async def get_task(id:int,
             session:Session = Depends(get_session),
             r_cli : Redis = Depends(get_redis_cli)):
    task_to_delete = session.get(Task,id)
    if not task_to_delete:
        raise HTTPException(status_code=400, detail=f"Task id {id} not found")
    session.delete(task_to_delete)
    session.commit()
    return