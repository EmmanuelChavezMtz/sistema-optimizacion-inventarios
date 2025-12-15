$(document).ready(function () {
    // Función para inicializar el autocompletado
    function initializeAutocomplete() {
        // Realizar una solicitud AJAX para obtener datos de autocompletado desde el servidor
        $.ajax({
            url: '/autocomplete', // Ruta del servidor para datos de autocompletado
            method: 'GET',
            success: function (data) {
                // Inicializar el widget de autocompletado con los datos obtenidos
                $('#search_term').autocomplete({
                    source: data, // Fuente de datos para autocompletado
                    minLength: 2, // Longitud mínima de caracteres para activar el autocompletado
                    messages: {
                        noResults: '', // Mensaje cuando no hay resultados
                        results: function () {} // Función para manipular los resultados
                    },
                    // Manejar la selección de un elemento en el autocompletado
                    select: function (event, ui) {
                        // Establecer el valor seleccionado en el campo de búsqueda
                        $('#search_term').val(ui.item.value);
                        // Enviar el formulario de búsqueda al servidor
                        $('#search-form').submit();
                    }
                });
            }
        });
    }

    // Llamar a la función de inicialización del autocompletado
    initializeAutocomplete();

    // Manejar el cambio en la selección del menú desplegable de filtros
    $('#filter-select').change(function () {
        // Enviar el formulario de búsqueda al servidor al cambiar la selección
        $('#search-form').submit();
    });
});