from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def welcome():
    return {"message": "Hello! My second CI/CD pipeline."}

@app.get("/health")
def health():
    return {"status": "healthy"}
