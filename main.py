from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="NeuroPredictive Twin API")

# Include all routes
app.include_router(router)

