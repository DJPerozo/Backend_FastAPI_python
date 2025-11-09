from fastapi import HTTPException, status
from Models.projects_models import Project
from Models.tasks_models import Tasks
from Models.user_models import User
from sqlalchemy.orm import Session, joinedload
from Schemas.project_schema import projectCreate

async def create_project(db: Session, data: projectCreate, current_user: User):
    try:
                
        new_project = Project(
            projectName=data.projectName,
            clientName=data.clientName,
            description=data.description,
            user_id=current_user.id
        )

        db.add(new_project)
        db.commit()
        db.refresh(new_project)
        return 'Proyecto creado con exito'

    except HTTPException:
        db.rollback()
    
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def get_all_projects(db: Session, current_user: User):
    try:
        projects = db.query(Project).filter(Project.user_id == current_user.id).all()
        return projects
    
    except HTTPException:
        db.rollback()    
    
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')



async def get_projects_with_tasks(db: Session, current_user: User):
    try:
        projects = db.query(Project).options(joinedload(Project.tasks)).filter(Project.user_id == current_user.id).all()
        return projects
    
    except HTTPException:
        db.rollback()

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def get_projects_with_tasks_id(db: Session, id: int, current_user: User):
    try:
        project = db.query(Project).options(joinedload(Project.tasks)).filter(Project.id == id).first()
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='El proyecto no existe')
        
        if not project.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Este proyecto pertenece aotro usuario, no estas autorizado')
        
        return project
    
    except HTTPException:
        raise
        
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')


async def get_by_id_project(db: Session, id: int, current_user: User):
    try:
        project = db.query(Project).filter(Project.id == id).first()
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='El proyecto no existe')

        if not project.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Este proyecto pertenece aotro usuario, no estas autorizado')

        return project
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')
    

async def update_project(db: Session, data: projectCreate, id: int, current_user: User):
    try:
        project = db.query(Project).filter(Project.id == id).first()
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='El proyecto no existe')
        
        
        if not project.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Este proyecto pertenece aotro usuario, no estas autorizado')

        for index, item in data.model_dump().items():
            setattr(project, index, item)

        db.commit()
        db.refresh(project)
        return 'Proyecro actualizado con exito'
    
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')        


async def delete_project(db: Session, id: int, current_user: User ):
    try:
        project = db.query(Project).filter(Project.id == id).first()
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='El proyecto no existe')
        

        if not project.user_id == current_user.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Este proyecto pertenece aotro usuario, no estas autorizado')

    
        db.delete(project)
        db.commit()
        return 'Proyecto eliminado con exito'
    
    except HTTPException:
        raise
    
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f'Algo salio mal ERROR: {str(e)}')  