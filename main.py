from fastapi import FastAPI
from routes.upload_routes import router as upload_router

app = FastAPI(title="RAG File Upload API")

# Register routes
app.include_router(upload_router)