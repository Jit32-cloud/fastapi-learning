from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message":"your name is jit samanta"}