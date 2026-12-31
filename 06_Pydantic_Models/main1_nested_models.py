from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Address(BaseModel):
    city : str
    pin : int

class User(BaseModel):
    name : str
    age : int
    address : Address            # nested model

@app.post("/create_user")
def create_user(user: User):
    return{
        "message": "user created",
        "data": user
    }