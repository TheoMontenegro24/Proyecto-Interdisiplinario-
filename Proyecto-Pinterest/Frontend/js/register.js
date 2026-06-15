"use strict";

const API_URL = "http://localhost:8000";

$(function () {

    $("#registerForm").on("submit", registrarUsuario);

});

function registrarUsuario(evento) {

    evento.preventDefault();

    $("#mensajeError").text("");

    const nombre = obtenerNombre();
    const correo = obtenerCorreo();
    const password = obtenerPassword();

    if (!validarNombre(nombre)) {

        mostrarError("Ingrese un nombre válido.");

        return;

    }

    if (!validarCorreo(correo)) {

        mostrarError("Ingrese un correo válido.");

        return;

    }

    if (password.length < 6) {

        mostrarError("La contraseña debe tener al menos 6 caracteres.");

        return;

    }

    const usuario = {

        nombre: nombre,

        username: generarUsername(nombre),

        correo: correo,

        password: password

    };

    $.ajax({

        url: `${API_URL}/usuarios`,

        method: "POST",

        contentType: "application/json",

        dataType: "json",

        timeout: 10000,

        data: JSON.stringify(usuario)

    })

    .done(function () {

        window.location.replace("login.html");

    })

    .fail(function (xhr) {

        if (xhr.status === 409) {

            mostrarError("El correo ya está registrado.");

            return;

        }

        mostrarError("No fue posible registrar el usuario.");

    });

}

function obtenerNombre() {

    return $("#nombre").val().trim();

}

function obtenerCorreo() {

    return $("#correo").val().trim().toLowerCase();

}

function obtenerPassword() {

    return $("#clave").val();

}

function generarUsername(nombre) {

    return nombre
        .toLowerCase()
        .trim()
        .replace(/\s+/g, "")
        .replace(/[^a-z0-9]/g, "");

}

function validarNombre(nombre) {

    return nombre.length >= 3;

}

function validarCorreo(correo) {

    const expresion = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return expresion.test(correo);

}

function mostrarError(texto) {

    $("#mensajeError").text(texto);

}