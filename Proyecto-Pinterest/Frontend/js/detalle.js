const API_URL = "http://localhost:8000";

$(function () {

    const parametros = new URLSearchParams(

        window.location.search

    );

    const id = parametros.get("id");

    cargarPublicacion(id);

    cargarComentarios(id);

    cargarLikes(id);

});


function cargarPublicacion(id) {

    $.get(

        API_URL + "/publicaciones/" + id,

        function (data) {

            $("#titulo").text(

                data.titulo

            );

            $("#imagen").attr(

                "src",

                data.imagen_url

            );

        }

    );

}


function cargarComentarios(id) {

    $.get(

        API_URL + "/comentarios/" + id,

        function (comentarios) {

            const contenedor = $("#comentarios");

            contenedor.empty();

            $.each(

                comentarios,

                function (_, comentario) {

                    $("<p>")

                        .text(

                            comentario.comentario

                        )

                        .appendTo(

                            contenedor

                        );

                }

            );

        }

    );

}


function cargarLikes(id) {

    $.get(

        API_URL + "/likes/" + id,

        function (data) {

            $("#likes").text(

                data.total

            );

        }

    );

}