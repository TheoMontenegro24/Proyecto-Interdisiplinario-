"use strict";

const API_URL = "http://localhost:8000";

$(function () {

    cargarPublicaciones();

});

function cargarPublicaciones() {

    const $galeria = $("#galeria");

    $galeria.empty();

    $.ajax({

        url: `${API_URL}/publicaciones`,
        method: "GET",
        dataType: "json",
        timeout: 10000

    })

    .done(function (publicaciones) {

        if (!Array.isArray(publicaciones)) {
            mostrarMensaje("No existen publicaciones.");
            return;
        }

        if (publicaciones.length === 0) {
            mostrarMensaje("No existen publicaciones.");
            return;
        }

        $.each(publicaciones, function (_, publicacion) {

            crearTarjeta(publicacion);

        });

    })

    .fail(function () {

        mostrarMensaje("Error al cargar las publicaciones.");

    });

}

function crearTarjeta(publicacion) {

    const $galeria = $("#galeria");

    const id = Number(publicacion.id);

    const titulo = String(publicacion.titulo ?? "");

    const imagen = String(publicacion.imagen_url ?? "");

    const $article = $("<article>", {
        class: "pin"
    });

    const $enlace = $("<a>", {
        href: `detalle.html?id=${encodeURIComponent(id)}`
    });

    const $img = $("<img>", {
        loading: "lazy",
        decoding: "async",
        alt: titulo
    });

    $img.attr("src", imagen);

    const $titulo = $("<h3>");

    $titulo.text(titulo);

    $enlace.append($img);

    $article.append($enlace);
    $article.append($titulo);

    $galeria.append($article);

}

function mostrarMensaje(texto) {

    const $mensaje = $("<p>", {
        class: "mensaje"
    });

    $mensaje.text(texto);

    $("#galeria").append($mensaje);

}
