import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.project import ProjectCreate, ProjectResponse
from app.services.project_service import project_service


router = APIRouter()


@router.post(
    "",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a project",
)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
) -> ProjectResponse:
    return project_service.create_project(
        db,
        project_data,
    )


@router.get(
    "",
    response_model=list[ProjectResponse],
    summary="List projects",
)
def list_projects(
    db: Session = Depends(get_db),
) -> list[ProjectResponse]:
    return project_service.list_projects(db)


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
    summary="Get a project",
)
def get_project(
    project_id: uuid.UUID,
    db: Session = Depends(get_db),
) -> ProjectResponse:
    return project_service.get_project(
        db,
        project_id,
    )