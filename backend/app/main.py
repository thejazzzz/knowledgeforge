from fastapi import FastAPI

app = FastAPI(
    title="KnowledgeForge API",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "KnowledgeForge API Running"
    }
