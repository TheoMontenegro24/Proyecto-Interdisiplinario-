from fastapi import APIRouter
from fastapi import Depends

from sqlmodel import Session

from db import get_session

import crud

router = APIRouter(
    prefix="/likes",
    tags=["Likes"]
)


@router.get("/{publicacion_id}")
def obtener_likes(
    publicacion_id: int,
    session: Session = Depends(get_session)
):

    return {

        "total": crud.contar_likes(

            session,

            publicacion_id

        )

    }


@router.post("")
def agregar_like(

    usuario_id: int,

    publicacion_id: int,

    session: Session = Depends(get_session)

):

    crud.agregar_like(

        session,

        usuario_id,

        publicacion_id

    )

    return {

        "total": crud.contar_likes(

            session,

            publicacion_id

        )

    }