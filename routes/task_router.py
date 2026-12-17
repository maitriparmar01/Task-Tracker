from fastapi import APIRouter, Response
from controllers.task_controller import create_task_controller, get_task_controller, get_task_by_id_controller, update_task_controller, delete_task_controller
from models.task_model import Task

taskRouter = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


@taskRouter.post("/")
async def create_task(task: Task, response: Response):
    return await create_task_controller(task, response)


@taskRouter.get("/")
async def get_tasks(response: Response):
    return await get_task_controller(response)


@taskRouter.get("/{taskid}")
async def get_task(taskid: int, response: Response):
    return await get_task_by_id_controller(taskid, response)


@taskRouter.put("/{taskid}")
async def update_task(taskid: int, task: Task, response: Response):
    return await update_task_controller(taskid, task, response)


@taskRouter.delete("/{taskid}")
async def delete_task(taskid: int, response: Response):
    return await delete_task_controller(taskid, response)