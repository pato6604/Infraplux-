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

document.addEventListener('DOMContentLoaded', function () {
  const modal = document.getElementById('modalNuevoPedido');
  const btnAbrir = document.getElementById('btnNuevoPedido');
  const btnCerrar = document.getElementById('cerrarModal');

  btnAbrir.addEventListener('click', () => {
    modal.style.display = 'block';
  });

  btnCerrar.addEventListener('click', () => {
    modal.style.display = 'none';
  });

  window.addEventListener('click', function (event) {
    if (event.target == modal) {
      modal.style.display = 'none';
    }
  });
});

document.querySelector('.btn-pedido').addEventListener('click', function() {
    document.getElementById('modalNuevoPedido').style.display = 'block';
});

document.getElementById('cerrarModal').addEventListener('click', function() {
    document.getElementById('modalNuevoPedido').style.display = 'none';
});
