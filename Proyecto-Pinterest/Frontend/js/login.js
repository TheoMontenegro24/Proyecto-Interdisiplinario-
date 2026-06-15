"use strict";

const API_URL = "http://localhost:8000";

$(function () {

    $("#loginForm").on("submit", iniciarSesion);

});

function iniciarSesion(evento) {

    evento.preventDefault();

    $("#mensajeError").text("");

    const correo = obtenerCorreo();

    const password = obtenerPassword();

    if (!validarCorreo(correo)) {

        mostrarError("Ingrese un correo válido.");

        return;

    }

    if (password.length < 4) {

        mostrarError("La contraseña es incorrecta.");

        return;

    }

    $.ajax({

        url: `${API_URL}/login`,

        method: "POST",

        contentType: "application/json",

        dataType: "json",

        timeout: 10000,

        data: JSON.stringify({

            correo: correo,

            password: password

        })

    })

    .done(function (usuario) {

        guardarSesion(usuario);

        window.location.replace("index.html");

    })

    .fail(function () {

        mostrarError("Correo o contraseña incorrectos.");

    });

}

function obtenerCorreo() {

    return $("#correo").val().trim();

}

function obtenerPassword() {

    return $("#clave").val();

}

function validarCorreo(correo) {

    const expresion = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return expresion.test(correo);

}

function guardarSesion(usuario) {

    if (!usuario) {

        return;

    }

    const datos = {

        id: usuario.id,

        nombre: usuario.nombre,

        correo: usuario.correo

    };

    localStorage.setItem(

        "usuario",

        JSON.stringify(datos)

    );

}

function mostrarError(texto) {

    $("#mensajeError").text(texto);

}