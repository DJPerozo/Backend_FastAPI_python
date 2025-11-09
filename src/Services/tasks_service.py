from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload
from Models.projects_models import Project
from Models.tasks_models import Tasks
from Models.user_models import User
from Schemas.tasks_schemas import TasksCreate, TasksUpdate, TasksUpdatePatch



async def create_tasks(db: Session, data: TasksCreate, current_user: User):
    try:
        projectExist = db.query(Project).filter(Project.id == data.project_id).first()
        if not projectExist:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='El proyecto no existe')

        if not projectExist.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='No estas autorizado')
        
        new_task = Tasks(
            name= data.name,
            description=data.description,
            project_id=projectExist.id,
            user_id=current_user.id
        )

        db.add(new_task)
        db.commit()
        db.refresh(new_task)
        return 'Tarea agregada con exito'
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')
    

async def get_all_tasks(db: Session, current_user: User):
    try:
        tasks = db.query(Tasks).filter(Tasks.user_id == current_user.id).all()
        return tasks

    except HTTPException:
        db.rollback()

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')
    

async def get_all_with_project(db : Session, current_user: User):
    try:
        tasks = db.query(Tasks).options(joinedload(Tasks.project)).filter(Tasks.user_id == current_user.id).all()
        return tasks
    
    except HTTPException:
        db.rollback()

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def get_tasks_id_with_project(db: Session, id: int, current_user: User):
    try:
        task = db.query(Tasks).options(joinedload(Tasks.project)).filter(Tasks.id == id).first()
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La tarea no existe')
        
        if not task.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Esta tarea pertenece a otro usuario, no estas autorizado')

        return task
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def get_by_id_tasks(db: Session, id: int, current_user: User):
    try:
        task = db.query(Tasks).filter(Tasks.id == id).first()
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La tarea no existe')

        if not task.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Esta tarea pertenece a otro usuario, no estas autorizado')

        return task
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')
    


async def update_task(db: Session, id: int, data: TasksUpdate, current_user: User):
    try:
        tasks_instance = db.query(Tasks).filter(Tasks.id == id).first()
        if not tasks_instance:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La tarea no existe')

        if not tasks_instance.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Esta tarea pertenece a otro usuario, no estas autorizado')

        for index, item in data.model_dump().items():
            setattr(tasks_instance, index, item)

        db.commit()
        db.refresh(tasks_instance)
        return 'Tarea actualizada con exito'
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')
    

async def delete_task(db: Session, id: int, current_user: User):
    try:
        task = db.query(Tasks).filter(Tasks.id == id).first()
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La tarea no existe')
        
        if not task.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Esta tarea pertenece a otro usuario, no estas autorizado')

        db.delete(task)
        db.commit()
        return 'tarea eliminada con exito'
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def update_tasks_patch(db: Session, id: int, data: TasksUpdatePatch, current_user: User ):
    try:
        task = db.query(Tasks).filter(Tasks.id == id).first()
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La tarea no existe')
        
        if not task.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Esta tarea pertenece a otro usuario, no estas autorizado')
        
        if data.status is not None:
            task.status = data.status

        db.commit()
        db.refresh(task)
        return 'Estado acualizado con exito'  
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')