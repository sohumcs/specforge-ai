import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project


class ProjectRepository:
    def create(
        self,
        db: Session,
        *,
        name: str,
        description: str | None,
    ) -> Project:
        project = Project(
            name=name,
            description=description,
        )

        db.add(project)
        db.commit()
        db.refresh(project)

        return project

    def list_all(
        self,
        db: Session,
    ) -> list[Project]:
        statement = select(Project).order_by(
            Project.created_at.desc()
        )

        return list(
            db.scalars(statement).all()
        )

    def get_by_id(
        self,
        db: Session,
        project_id: uuid.UUID,
    ) -> Project | None:
        return db.get(
            Project,
            project_id,
        )


project_repository = ProjectRepository()