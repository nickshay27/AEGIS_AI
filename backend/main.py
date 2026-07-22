from fastapi import FastAPI

app = FastAPI(
    title="AEGIS AI",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to AEGIS AI"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }