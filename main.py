from fastapi import FastAPI
from routes.task_router import taskRouter

app = FastAPI()

app.include_router(taskRouter) 