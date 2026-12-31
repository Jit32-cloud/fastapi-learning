from fastapi import FastAPI

app = FastAPI()

# optional parameters 
@app.get("/users")
def get_users(name: str = None):
    return{"name": name}

# default values
@app.get("/limit")
def get_limits(limit: int = 140):
    return{"limit": limit}

# multipe query parameters
@app.get("/products")
def get_products(name : str = None , price : int = None):
    return{
        "name" : name,
        "price" : price
    }
