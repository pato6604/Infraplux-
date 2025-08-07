function filtrarTabla(selectorInput, selectorFilas) {
    const input = document.querySelector(selectorInput);
    const filas = document.querySelectorAll(selectorFilas);

    input.addEventListener("keyup", function () {
        const texto = this.value.toLowerCase();
        filas.forEach(fila => {
            const contenido = fila.textContent.toLowerCase();
            fila.style.display = contenido.includes(texto) ? "" : "none";
        });
    });
}

document.addEventListener("DOMContentLoaded", function () {
    if (document.querySelector(".input-busqueda")) {
        filtrarTabla(".input-busqueda", "tbody tr");
    }

    // Podés agregar más funciones acá (menú, validaciones, etc.)
});