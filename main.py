from fastapi import FastAPI
import uvicorn
from datetime import datetime

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "running",
        "service": "Nifty Auto Trader",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

@app.get("/health")
def health():
    return {"ok": True}

if _name_ == "_main_":
    uvicorn.run(app, host="0.0.0.0", port=8000)
