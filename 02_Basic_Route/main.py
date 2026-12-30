from fastapi import FastAPI

app = FastAPI()

# home route
@app.get("/")
def home():
    return{"message":"this is home page"}

# about page
@app.get("/about")
def about():
    return{"message":"this is about page"}

# users page
@app.get("/users")
def users():
    return{
        "users":["rohit", "mohit", "jit"]
    }