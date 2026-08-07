from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI(
    title="Task Manager API",
    description="Evaluation finale LOG3550",
    version="1.0.0" 
)


class TaskCreate(BaseModel):
    title: str = Field(..., min_lenght=1, max_lenght=100)
    description: Optional[str] = Field(default=None, max_lenght=500)
    completed: bool = False


class Task(TaskCreate):
        id: int


tasks: list[Task] = [
    Task(
        id=1,
        title="Decouvrir FastAPI",
        description="Creer et tester une API REST",
        completed=False,
    )
]


@app.get ("/", tags=["Accueil"])
def home():
    return{"message": "Bienvenue sur Task Manager API"}


@app.get ("/student", tags=["Etudiant"])
def student_information():
    return {
         "name": "GASPARD RITJA-NAIKEY",
         "student_code": "GASR04600990",
    }


@app.get("/tasks", response_model=list[Task], tags=["Tasks"])
def list_tasks():
     return tasks


def find_task(task_id: int) -> Optional[Task]:
    for task in tasks:
        if task.id == task_id:
            return task
    return None


@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tache introuvable",
        )
    return task


@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
    )
def create_task(task_data: TaskCreate):
    new_id = max(task.id for task in tasks) + 1
    new_task = Task(id=new_id, **task_data.model_dump())
    tasks.append(new_task)
    return new_task


@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def update_task(task_id: int, task_data: TaskCreate):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tache introuvable",
        )
    
    task.title = task_data.title
    task.description = task_data.description
    task.completed = task_data.completed
    return task


@app.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tache introuvable",
        )
    
    tasks.remove(task)
    return {
        "message": "Tache supprimee avec succes",
        "delete_task": task,
        }
