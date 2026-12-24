# Riesgo de Influenza Aviar 🦠

Evalúa el **riesgo del entorno** de un plantel avícola sobre un mapa: dónde está, qué
hay alrededor y cuánta presión de virus tiene la zona.

- URL: https://avivet.cl/avivet/riesgo-ia/ (`noindex`, herramienta interna)
- Stack: HTML/JS vanilla, Leaflet + markercluster + heat (CDN con versión fija). Sin build.

## Puntaje

Seis factores de 0 a 3 puntos, **total 0–18**:
BAJO 0–5 · MEDIO 6–10 · ALTO 11–13 · MUY ALTO 14–18.

| Factor | 3 pts |
|---|---|
| 💧 Distancia a cuerpos de agua (OSM + DGA, 6 km) | < 500 m |
| 🏭 Planteles cercanos (5 km) | ≥ 2 |
| 📅 Estación del año | nov–mar (verano austral) |
| 🐔 Tipo de producción | traspatio o libre pastoreo |
| 🦠 Brotes IA cercanos (radio elegible) | ≥ 6 |
| 🦅 Aves silvestres de riesgo (5 km) | especie de peso ≥ 7 |

Si al calcular **no responde ninguna fuente de agua**, ese factor queda en 0 y el
resultado lo advierte: el puntaje está incompleto, no significa «sin agua cerca».

## Fuentes de datos

- **Agua**: Overpass (OpenStreetMap) + capas de ríos y lagos de la DGA. También se
  puede marcar agua a mano en el mapa.
- **Brotes**: WAHIS/OMSA de Chile, Perú, Argentina y Bolivia, embebidos en
  `index.html`. Los actualiza solo `scripts/actualizar_brotes.py` el día 1 de cada
  mes (workflow `.github/workflows/actualizar-brotes-wahis.yml`). Manual:
  `gh workflow run actualizar-brotes-wahis.yml -R Alazoe/avivet`.
  El aviso rojo del encabezado (cantidad, años, activos del último año y regiones)
  **se arma con esos datos**, no se escribe a mano.
- **Aves**: eBird (30 días, requiere clave propia que se pega una vez y queda en
  `localStorage`; nunca en el repo) + iNaturalist (60 días) y GBIF para el informe.
- **Planteles**: los que se guardan a mano, más el detector satelital por IA.

## Detector satelital (opcional, local)

El botón «🛰️ Detectar con IA» llama a `http://127.0.0.1:8077`, que es el backend
Flask del detector de gallineros (fuera de este repo). Si no está corriendo, la app
avisa y se sigue trabajando con el conteo manual. En avivet.cl el botón aparece,
pero solo funciona con el detector levantado en el mismo equipo.

## Informe

«📄 Informe para presentación (imagen)» arma una lámina PNG con el resultado, el
mapa satelital con anillos de 500 m / 2 km / 5 km, hallazgos, aves de riesgo y
recomendaciones (html2canvas desde cdnjs).
