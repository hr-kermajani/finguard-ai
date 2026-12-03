from fastapi import FastAPI

# Create a FastAPI instance
app = FastAPI(
    title = "FinGuard AI API",
    description = "Backend API for the FinGuard AI project",
    version = "0.1.0"
    )

@app.get("/")
def root():
    return {
        "message": "Welcome to the FinGuard AI API",
        "status": "API is running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "message": "The API is up and running",    
        "status": "healthy"
    }