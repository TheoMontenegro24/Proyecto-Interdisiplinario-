from sqlmodel import Session, select
from models import Publicacion
from models import Comentario
from models import Usuario
from models import Like
from passlib.context import CryptContext

from aws_service import (
    subir_imagen,
    obtener_url,
    eliminar_imagen
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def crear_usuario(
    session: Session,
    usuario: Usuario
):

    usuario.password = pwd_context.hash(
        usuario.password
    )

    session.add(usuario)

    session.commit()

    session.refresh(usuario)

    return usuario


def login(
    session: Session,
    correo: str,
    password: str
):

    statement = select(
        Usuario
    ).where(
        Usuario.correo == correo
    )

    usuario = session.exec(
        statement
    ).first()

    if usuario is None:
        return None

    if not pwd_context.verify(
        password,
        usuario.password
    ):
        return None

    return usuario


def crear_publicacion(
    session: Session,
    titulo: str,
    descripcion: str,
    usuario_id: int,
    imagen
):

    key = subir_imagen(imagen)

    publicacion = Publicacion(

        titulo=titulo,

        descripcion=descripcion,

        usuario_id=usuario_id,

        s3_key=key

    )

    session.add(publicacion)

    session.commit()

    session.refresh(publicacion)

    return publicacion


def obtener_publicaciones(session: Session):

    publicaciones = session.exec(

        select(Publicacion)

    ).all()

    resultado = []

    for item in publicaciones:

        resultado.append({

            "id": item.id,

            "titulo": item.titulo,

            "descripcion": item.descripcion,

            "usuario_id": item.usuario_id,

            "fecha_creacion": item.fecha_creacion,

            "imagen_url": obtener_url(item.s3_key)

        })

    return resultado


def obtener_publicacion(session: Session, publicacion_id: int):

    publicacion = session.get(

        Publicacion,

        publicacion_id

    )

    if publicacion is None:

        return None

    return {

        "id": publicacion.id,

        "titulo": publicacion.titulo,

        "descripcion": publicacion.descripcion,

        "usuario_id": publicacion.usuario_id,

        "fecha_creacion": publicacion.fecha_creacion,

        "imagen_url": obtener_url(

            publicacion.s3_key

        )

    }


def eliminar_publicacion(

    session: Session,

    publicacion_id: int

):

    publicacion = session.get(

        Publicacion,

        publicacion_id

    )

    if publicacion is None:

        return False

    eliminar_imagen(

        publicacion.s3_key

    )

    session.delete(publicacion)

    session.commit()

    return True


def crear_comentario(

    session: Session,

    comentario: Comentario

):

    session.add(comentario)

    session.commit()

    session.refresh(comentario)

    return comentario


def obtener_comentarios(

    session: Session,

    publicacion_id: int

):

    statement = select(

        Comentario

    ).where(

        Comentario.publicacion_id == publicacion_id

    )

    return session.exec(

        statement

    ).all()


def agregar_like(

    session: Session,

    usuario_id: int,

    publicacion_id: int

):

    existe = session.exec(

        select(Like).where(

            Like.usuario_id == usuario_id,

            Like.publicacion_id == publicacion_id

        )

    ).first()

    if existe:

        return existe

    like = Like(

        usuario_id=usuario_id,

        publicacion_id=publicacion_id

    )

    session.add(like)

    session.commit()

    session.refresh(like)

    return like


def contar_likes(

    session: Session,

    publicacion_id: int

):

    statement = select(

        Like

    ).where(

        Like.publicacion_id == publicacion_id

    )

    likes = session.exec(

        statement

    ).all()

    return len(likes)

def obtener_publicaciones_usuario(

    session,

    usuario_id

):

    publicaciones = session.exec(

        select(

            Publicacion

        ).where(

            Publicacion.usuario_id == usuario_id

        )

    ).all()

    resultado = []

    for item in publicaciones:

        resultado.append({

            "id": item.id,

            "titulo": item.titulo,

            "descripcion": item.descripcion,

            "usuario_id": item.usuario_id,

            "fecha_creacion": item.fecha_creacion,

            "imagen_url": obtener_url(

                item.s3_key

            )

        })

    return resultado