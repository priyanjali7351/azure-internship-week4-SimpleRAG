from fastapi import FastAPI
from routers import upload, ask

app = FastAPI(title="RAG Document QA", version="1.0")

app.include_router(upload.router, tags=["upload"])
app.include_router(ask.router, tags=["qa"])

@app.get("/")
def root():
    return {"message": "RAG QA System is running "}


# Run: uvicorn main:app --reload
