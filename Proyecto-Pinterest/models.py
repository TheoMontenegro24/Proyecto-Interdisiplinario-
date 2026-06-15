from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class Usuario(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    nombre: str

    username: str = Field(index=True, unique=True)

    correo: str = Field(index=True, unique=True)

    password: str

    fecha_registro: datetime = Field(default_factory=datetime.utcnow)


class Publicacion(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    titulo: str

    descripcion: str

    s3_key: str = Field(index=True, unique=True)

    usuario_id: int = Field(foreign_key="usuario.id")

    fecha_creacion: datetime = Field(default_factory=datetime.utcnow)


class Comentario(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    comentario: str

    usuario_id: int = Field(foreign_key="usuario.id")

    publicacion_id: int = Field(foreign_key="publicacion.id")

    fecha_creacion: datetime = Field(default_factory=datetime.utcnow)


class Like(SQLModel, table=True):

    id: Optional[int] = Field(default=None, primary_key=True)

    usuario_id: int = Field(foreign_key="usuario.id")

    publicacion_id: int = Field(foreign_key="publicacion.id")