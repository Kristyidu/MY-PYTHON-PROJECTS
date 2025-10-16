from fastapi import FastAPI
import uvicorn
app = FastAPI(title="Docker HandsOn API", version="1.0-slim")

@app.get("/")

asyn def root():
    return {"message": "Hello", "status": "Container is running in successfully", "version": "v1.0-slim", "port": 8000}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)