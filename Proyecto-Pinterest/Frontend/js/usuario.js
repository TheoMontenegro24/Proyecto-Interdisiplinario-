const API_URL = "http://localhost:8000";

$(function () {

    const usuario = JSON.parse(

        localStorage.getItem(

            "usuario"

        )

    );

    if (!usuario) {

        window.location.href =

            "login.html";

        return;

    }

    $("#nombre").text(

        usuario.nombre

    );

    $("#username").text(

        "@" + usuario.username

    );

    $.get(

        API_URL +

        "/usuarios/" +

        usuario.id +

        "/publicaciones",

        function (publicaciones) {

            const contenedor = $("#publicaciones");

            contenedor.empty();

            $.each(

                publicaciones,

                function (_, item) {

                    const article = $("<article>");

                    const enlace = $("<a>");

                    const imagen = $("<img>");

                    imagen.attr(

                        "src",

                        item.imagen_url

                    );

                    enlace.attr(

                        "href",

                        "detalle.html?id=" +

                        item.id

                    );

                    enlace.append(

                        imagen

                    );

                    article.append(

                        enlace

                    );

                    contenedor.append(

                        article

                    );

                }

            );

        }

    );

});