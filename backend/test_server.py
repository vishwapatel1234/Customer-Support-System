from fastapi import FastAPI
import uvicorn
import time

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    print("MINIMAL APP STARTUP")

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    print("Running directly...")
    uvicorn.run(app, host="127.0.0.1", port=8001)
