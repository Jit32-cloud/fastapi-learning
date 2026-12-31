from fastapi import FastAPI

app = FastAPI()

# post request
@app.post("/create_user")
def create_user(user: dict):
    return{
        "message": "user created",
        "data": user
    }