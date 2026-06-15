from fastapi import APIRouter
from fastapi import Depends

from sqlmodel import Session

from db import get_session

from models import Usuario

import crud

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)


@router.post("")
def crear_usuario(

    usuario: Usuario,

    session: Session = Depends(get_session)

):

    return crud.crear_usuario(

        session,

        usuario

    )

@router.get("/{usuario_id}/publicaciones")
def publicaciones_usuario(

    usuario_id: int,

    session: Session = Depends(

        get_session

    )

):

    return crud.obtener_publicaciones_usuario(

        session,

        usuario_id

    )