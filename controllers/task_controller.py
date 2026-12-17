from models.task_model import Task
from fastapi import Response

tasks = []
id = 0


async def create_task_controller(task: Task, response: Response):
    global id
    id += 1
    task.id = id
    tasks.append(task)
    response.status_code = 201
    return {"message": "Task added successfully", "task": task}


async def get_task_controller(response: Response):
    response.status_code = 200
    return {"tasks": tasks}


async def get_task_by_id_controller(taskid: int, response: Response):
    try:
        for task in tasks:
            if task.id == taskid:
                response.status_code = 200
                return {"task": task}

        response.status_code = 404
        return {"message": "Task not found"}

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": str(e)}


async def update_task_controller(taskid: int, task: Task, response: Response):
    try:
        for index in range(0, len(tasks)):
            if tasks[index].id == taskid:
                task.id = taskid
                tasks[index] = task
                response.status_code = 200
                return {"message": "Task updated successfully", "task": task}

        response.status_code = 404
        return {"message": "Task not found"}


    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": str(e)}

async def delete_task_controller(taskid: int, response: Response):
    try:
        for index in range(0, len(tasks)):
            if tasks[index].id == taskid:
                tasks.pop(index)
                return Response(status_code=204)

        response.status_code = 404
        return {"message": "Task not found"}

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": str(e)}