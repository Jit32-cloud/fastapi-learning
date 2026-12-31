from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# create schemas
class User(BaseModel):
    name : str
    pin : int
    city : str

@app.post("/create_user")
def create_user(user: User):
    return{
        "message": "user created",
        "data": user
    }