// Consume la API a través del proxy /api/ de Nginx (mismo origen, sin CORS).
async function cargarEstado() {
  const estado = document.getElementById('estado');
  const detalle = document.getElementById('detalle-estado');
  try {
    const resp = await fetch('/api/health');
    if (!resp.ok) throw new Error('HTTP ' + resp.status);
    const data = await resp.json();
    estado.textContent = 'Servicio operativo (' + data.status + ')';
    estado.className = 'estado estado-ok';
    detalle.textContent = 'API: ' + data.service + ' · entorno: ' + data.environment;
  } catch (err) {
    estado.textContent = 'Servicio no disponible';
    estado.className = 'estado estado-error';
    detalle.textContent = String(err.message);
  }
}

async function cargarHorarios() {
  const tbody = document.getElementById('horarios');
  const lista = document.getElementById('especialidades');
  try {
    const resp = await fetch('/api/appointments');
    if (!resp.ok) throw new Error('HTTP ' + resp.status);
    const data = await resp.json();

    const especialidades = new Set();
    data.appointments.forEach(function (h) {
      especialidades.add(h.specialty);
      const fila = document.createElement('tr');
      [h.specialty, h.date, h.time, h.status].forEach(function (valor) {
        const celda = document.createElement('td');
        celda.textContent = valor; // textContent evita inyección de HTML
        fila.appendChild(celda);
      });
      tbody.appendChild(fila);
    });

    especialidades.forEach(function (nombre) {
      const li = document.createElement('li');
      li.textContent = nombre;
      lista.appendChild(li);
    });
  } catch (err) {
    const fila = document.createElement('tr');
    const celda = document.createElement('td');
    celda.colSpan = 4;
    celda.textContent = 'No fue posible cargar los horarios (' + err.message + ')';
    fila.appendChild(celda);
    tbody.appendChild(fila);
  }
}

cargarEstado();
cargarHorarios();