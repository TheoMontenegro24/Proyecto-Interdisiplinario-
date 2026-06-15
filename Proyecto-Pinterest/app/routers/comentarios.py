from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlmodel import Session

from db import get_session

from models import Comentario

import crud

router = APIRouter(
    prefix="/comentarios",
    tags=["Comentarios"]
)


@router.get("/{publicacion_id}")
def listar_comentarios(
    publicacion_id: int,
    session: Session = Depends(get_session)
):

    return crud.obtener_comentarios(
        session,
        publicacion_id
    )


@router.post("")
def crear_comentario(
    comentario: Comentario,
    session: Session = Depends(get_session)
):

    return crud.crear_comentario(
        session,
        comentario
    )