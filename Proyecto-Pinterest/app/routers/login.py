from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

import crud

from db import get_session

from schemas import LoginRequest

router = APIRouter()


@router.post("/login")
def iniciar_sesion(
    datos: LoginRequest,
    session: Session = Depends(get_session)
):

    usuario = crud.login(
        session,
        datos.correo,
        datos.password
    )

    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Credenciales incorrectas"
        )

    return usuario