import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException
import uvicorn

# Create FastAPI instance
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Prediction API is running",
            "status": "healthy"}

# Run the app
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
