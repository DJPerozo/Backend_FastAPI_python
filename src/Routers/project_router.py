from fastapi import APIRouter, Depends, status
from typing import List

from Config.db import get_db
from sqlalchemy.orm import Session


from Schemas.project_schema import projectCreate, ProjectResponse
from Schemas.RelationSchemas.RelationSchemas import ProjectsWithTasks
from Models.user_models import User
from middleware.verify_jwt import get_current_user
from Services.project_service import create_project, get_all_projects, get_projects_with_tasks, get_projects_with_tasks_id, get_by_id_project, update_project, delete_project

project_router = APIRouter(prefix='/api/projects')


@project_router.post('/', response_model=str, status_code=status.HTTP_201_CREATED)
async def create(project: projectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await  create_project(db, project, current_user)


@project_router.get('/', response_model=List[ProjectResponse], status_code=status.HTTP_200_OK)
async def get_all(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_all_projects(db, current_user)


@project_router.get('/with-tasks', response_model=List[ProjectsWithTasks], status_code=status.HTTP_200_OK)
async def projects_with_tasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_projects_with_tasks(db, current_user)


@project_router.get('/{id}/with-tasks', response_model=ProjectsWithTasks, status_code=status.HTTP_200_OK)
async def get_id_projects_with_tasks(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_projects_with_tasks_id(db, id, current_user)


@project_router.get('/{id}', response_model=ProjectResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_by_id_project(db, id, current_user)


@project_router.put('/{id}', response_model=str, status_code=status.HTTP_200_OK)
async def update(id: int, project: projectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await update_project(db, project, id, current_user)


@project_router.delete('/{id}', response_model=str, status_code=status.HTTP_200_OK)
async def delete(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await delete_project(db, id, current_user)


