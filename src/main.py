from fastapi import FastAPI
from Routers.project_router import project_router
from Routers.tasks_router import tasks_router
from Routers.auth_router import auth_router

from fastapi.middleware.cors import CORSMiddleware
from Config.db import create_table
from Models.projects_models import Project
from Models.tasks_models import Tasks
from Models.user_models import User


print('Creando Tabla')
create_table()
print('Tabla creada con exito')

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)

app.include_router(project_router)
app.include_router(tasks_router)
app.include_router(auth_router)