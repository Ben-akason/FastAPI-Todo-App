from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
  return {"message" : "Welcome to the Todo App!"}

# # Get all todos
# @app.get("/todos")

# # Create a new todo item
# @app.post("/todos")

# # Get todo item by id
# @app.get("/todos")

# @app.patch("/todos")

# @app.put("/todos")

# $fastapi dev main.py OR $uvicorn main:app --reload

