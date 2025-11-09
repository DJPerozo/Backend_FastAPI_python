from fastapi import APIRouter, Depends, status
from typing import List

from sqlalchemy.orm import Session
from Config.db import get_db

from Schemas.tasks_schemas import TasksCreate, TasksResponse, TasksUpdate, TasksUpdatePatch
from Schemas.RelationSchemas.RelationSchemas import TasksWithProject

from Models.user_models import User
from middleware.verify_jwt import get_current_user

from Services.tasks_service import create_tasks, get_all_tasks, get_all_with_project, get_tasks_id_with_project, get_by_id_tasks, update_task, delete_task, update_tasks_patch

tasks_router = APIRouter(prefix='/api/tasks')


@tasks_router.post('/', response_model=str, status_code=status.HTTP_201_CREATED)
async def create(data: TasksCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await create_tasks(db, data, current_user)


@tasks_router.get('/', response_model=List[TasksResponse], status_code=status.HTTP_200_OK)
async def get_all(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_all_tasks(db, current_user)


@tasks_router.get('/{id}', response_model=TasksResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_by_id_tasks(db, id, current_user)


@tasks_router.get('/with-project', response_model=List[TasksWithProject], status_code=status.HTTP_200_OK)
async def get_with_project(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_all_with_project(db, current_user)


@tasks_router.get('/{id}/with-project', response_model=TasksWithProject, status_code=status.HTTP_200_OK)
async def get_task_id_project(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_tasks_id_with_project(db, id, current_user)



@tasks_router.put('/{id}', response_model=str, status_code=status.HTTP_200_OK)
async def update(id: int, data: TasksUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await update_task(db, id, data, current_user)


@tasks_router.delete('/{id}', response_model=str, status_code=status.HTTP_200_OK)
async def delete(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await delete_task(db, id, current_user)


@tasks_router.patch('/{id}', response_model=str, status_code=status.HTTP_200_OK)
async def update_patch(id: int, data: TasksUpdatePatch, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await update_tasks_patch(db, id, data, current_user)