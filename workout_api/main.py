from fastapi import FastAPI
from workout_api.contrib.routers import api_router

app = FastAPI(title="Workout APi")
app.include_router(api_router)