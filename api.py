import uvicorn
from pydantic import BaseModel
from fastapi import FastAPI
 
app = FastAPI()

@app.get("/exemplo")
def example():
    return "Olá mundo"

uvicorn.run(app, port=8000)

