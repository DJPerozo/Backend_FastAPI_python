from typing import List
from Schemas.project_schema import ProjectResponse
from Schemas.tasks_schemas import TasksResponse

class ProjectsWithTasks(ProjectResponse):
    tasks: List[TasksResponse] = []

class TasksWithProject(TasksResponse):
    project: ProjectResponse    
