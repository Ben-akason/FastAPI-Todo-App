from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel
from datetime import date, datetime

class Task(BaseModel):
  id: int
  title: str
  due_date: date
  priority: int | None = None

app = FastAPI()

# In memory storage
todo = []

def save_task(task: Task):
  if task.due_date < date.today():
    raise HTTPException(status_code=400, detail="Due date must be today or in the future")
  todo.append(task)
  return task

@app.get("/")
async def root():
  return {"message" : "Welcome to the Todo App!"}

# Get all todos
@app.get("/todos")
async def get_tasks():
  return todo

# Create a new task
@app.post("/todos")
async def create_task(task: Task):
  task = save_task(task)
  return {"created": task}

# Get task by id
@app.get("/todos/{id}")
async def get_task_by_id(id: int):
  for task in todo:
    if task.id == id:
      return task
  raise HTTPException(status_code=404, detail="Item not found")

# Partially replace task by id
@app.patch("/todos/{id}")
async def partial_update(id: int, title: str):
  for task in todo:
    if task.id == id:
      task.title = title
      return {"updated": task}
  raise HTTPException(status_code=404, detail="Item not found")
  
# Completely replace task by id
@app.put("/todos/{id}")
async def replace_task(id: int, new_task: Task):
  for i, task in enumerate(todo):
    if task.id == id:
      todo[i] = new_task
      return {"new_task": new_task}
  raise HTTPException(status_code=404, detail="Item not found")

# Delete a task by id
@app.delete("/todos/{id}")
async def delete_task(id: int):
  for task in todo:
    if task.id == id:
      todo.remove(task)
      return {"deleted": task}
  raise HTTPException(status_code=404, detail="Item not found")

# Add tasks in bulk
@app.post("/todos/bulk_create")
async def bulk_create_tasks(tasks: list[Task]):
  if not tasks:
    raise HTTPException(status_code=400, detail="Empty request body")
  for task in tasks:
    save_task(task)
  return {"created": tasks}
  
  

# $fastapi dev main.py OR $uvicorn main:app --reload

