const API_URL = "http://localhost:8000";

$(function () {

    $("#formPublicacion").on(

        "submit",

        function (e) {

            e.preventDefault();

            const usuario = JSON.parse(

                localStorage.getItem(

                    "usuario"

                )

            );

            const formData = new FormData();

            formData.append(

                "titulo",

                $("#titulo").val()

            );

            formData.append(

                "descripcion",

                $("#descripcion").val()

            );

            formData.append(

                "usuario_id",

                usuario.id

            );

            formData.append(

                "imagen",

                $("#imagen")[0].files[0]

            );

            $.ajax({

                url: API_URL + "/publicaciones",

                method: "POST",

                data: formData,

                processData: false,

                contentType: false,

                success: function () {

                    window.location.href = "index.html";

                },

                error: function () {

                    alert(

                        "No fue posible crear la publicación."

                    );

                }

            });

        }

    );

});