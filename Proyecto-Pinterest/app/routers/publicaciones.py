from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File
from fastapi import Form
from fastapi import HTTPException

from sqlmodel import Session

from db import get_session

import crud

router = APIRouter(
    prefix="/publicaciones",
    tags=["Publicaciones"]
)


@router.get("")
def listar_publicaciones(

    session: Session = Depends(get_session)

):

    return crud.obtener_publicaciones(session)


@router.get("/{publicacion_id}")
def obtener_publicacion(

    publicacion_id: int,

    session: Session = Depends(get_session)

):

    publicacion = crud.obtener_publicacion(

        session,

        publicacion_id

    )

    if publicacion is None:

        raise HTTPException(

            status_code=404,

            detail="Publicación no encontrada"

        )

    return publicacion


@router.post("")
def crear_publicacion(

    titulo: str = Form(...),

    descripcion: str = Form(...),

    usuario_id: int = Form(...),

    imagen: UploadFile = File(...),

    session: Session = Depends(get_session)

):

    return crud.crear_publicacion(

        session=session,

        titulo=titulo,

        descripcion=descripcion,

        usuario_id=usuario_id,

        imagen=imagen

    )


@router.delete("/{publicacion_id}")
def eliminar_publicacion(

    publicacion_id: int,

    session: Session = Depends(get_session)

):

    eliminado = crud.eliminar_publicacion(

        session,

        publicacion_id

    )

    if not eliminado:

        raise HTTPException(

            status_code=404,

            detail="Publicación no encontrada"

        )

    return {

        "mensaje": "Publicación eliminada"

    }