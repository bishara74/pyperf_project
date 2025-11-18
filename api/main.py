from fastapi import FastAPI
import pyperf_core  

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to PyPerf! Use /calculate/{number}"}

@app.get("/calculate/{number}")
def calculate_fib(number: int):
    
    result = pyperf_core.fib(number)
    
    return {"number": number, "fib_result": result}