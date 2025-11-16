from fastapi import FastAPI

app = FastAPI()

@app.get("/")

async def home():
    return {"message": "Welcome to the FastAPI application!"}

# New endpoint - Query parameter example
@app.get("/greet")

async def greet(name: str):
    return {"message": f"Hello, {name}!"}

# Get the square of a number
@app.get("/square/{number}")

async def square(number: int):
    result = number * number
    return {"number": number, "square": result}