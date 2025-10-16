from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

app = FastAPI(title="Todo list")


id_counter = 1  

class TaskCreate(BaseModel):
    title: str
    description: str

class Task(TaskCreate):
    id: int
    created_at: datetime
    updated_at: datetime
    is_completed: bool

class TaskUpdate(BaseModel):
    id: int  
    title: Optional[str] = None
    description: Optional[str] = None

class Database:
    def __init__(self):
        self.tasks: List[Task] = []  
    
    def add(self, task: Task):
        self.tasks.append(task)
    
    def get_tasks(self):
        return self.tasks

task_instance = Database()

def generate_next_id():
    global id_counter
    id_counter += 1

# Endpoints
@app.get("/")
def index():
    return {
        "message": "Todo App"
    }

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    if not task.title or not task.description:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,  
            detail="All fields are required"
        )
    
    global id_counter
    new_task = Task(
        title=task.title,
        description=task.description,
        id=id_counter,  
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        is_completed=False
    )
    
    generate_next_id()  
    task_instance.add(task=new_task)

    return {
        "success": True,
        "data": new_task,
        "message": "Task created successfully"
    }

@app.get("/tasks")
def get_all_task():
    tasks = task_instance.get_tasks()
    return {
        "data": tasks
    }

@app.patch("/tasks/")
def partial_update(task: TaskUpdate):
    if not task.title and not task.description:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,  
            detail="At least One field is required"  
        )
    
    task_found = False
    for task_in_db in task_instance.tasks:  
        if task_in_db.id == task.id:
            task_found = True
            if task.title is not None:
                task_in_db.title = task.title
            if task.description is not None:
                task_in_db.description = task.description
            task_in_db.updated_at = datetime.utcnow()  
            break
    
    if not task_found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return {
        "success": True,
        "message": "Task updated successfully"
    }