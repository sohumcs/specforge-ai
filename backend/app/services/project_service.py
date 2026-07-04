import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.repositories.project_repository import project_repository
from app.schemas.project import ProjectCreate


class ProjectService:
    def create_project(
        self,
        db: Session,
        project_data: ProjectCreate,
    ) -> Project:
        return project_repository.create(
            db,
            name=project_data.name,
            description=project_data.description,
        )

    def list_projects(
        self,
        db: Session,
    ) -> list[Project]:
        return project_repository.list_all(db)

    def get_project(
        self,
        db: Session,
        project_id: uuid.UUID,
    ) -> Project:
        project = project_repository.get_by_id(
            db,
            project_id,
        )

        if project is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found",
            )

        return project


project_service = ProjectService()