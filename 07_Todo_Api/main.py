from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    id : int
    title : str
    completed : bool

# create api
@app.post("/todos")
def create_todo(todo : Todo):
    todos.append(todo)
    return{"message":"Todo created",
           "data":todo
        }

# get api
@app.get("/todos")
def get_todos():
    return todos

# get api -> get single data based on id 
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for i in todos:
        if i.id == todo_id:
            return i
    return{"error" : "data not found"} 

# update Api (put)
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, i in enumerate(todos):
        if i.id == todo_id:
            todos[index] = updated_todo
            return{
                "message": "data updated",
                "data": updated_todo
            }
    return{"error" : "data not found"}

#delete Api (pop)
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id : int):
    for index , i in enumerate(todos):
        if i.id == todo_id:
            todos.pop(index)
            return {"message":"data deleted"}
    return{"error" : "data not found"}