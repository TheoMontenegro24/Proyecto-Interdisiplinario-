from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel


class UsuarioCreate(SQLModel):

    nombre: str

    username: str

    correo: str

    password: str


class UsuarioResponse(SQLModel):

    id: int

    nombre: str

    username: str

    correo: str


class LoginRequest(SQLModel):

    correo: str

    password: str


class PublicacionCreate(SQLModel):

    titulo: str

    descripcion: str


class PublicacionResponse(SQLModel):

    id: int

    titulo: str

    descripcion: str

    imagen_url: str

    usuario_id: int

    fecha_creacion: datetime


class ComentarioCreate(SQLModel):

    comentario: str


class ComentarioResponse(SQLModel):

    id: int

    comentario: str

    usuario_id: int

    publicacion_id: int

    fecha_creacion: datetime


class LikeResponse(SQLModel):

    total: int