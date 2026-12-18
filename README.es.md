# ARA 1482 — Particles in Space Lab

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1482 logo">

> Siente los cinturones de Van Allen antes que tu satélite.

## Qué hace

Un laboratorio local del entorno de partículas en el espacio: elige altitud, inclinación, blindaje de aluminio, actividad solar y duración de la misión y obtén región del cinturón, índice de flujo atrapado, tasa de dosis tras el blindaje, dosis total y riesgo de evento único — con panel trilingüe dibujado como arcos de los cinturones de radiación.

![print](assets/print.png)

## Demo offline determinista

```console
$ ./bin/ara1482 demo
ARA 1482 Particles in Space Lab — demo (GPS-like orbit, 20200 km)
region=Outer belt (electrons) L=4.17 flux=9.41/10 dose=90.48 mrad/day TID=0.165 krad SEE=high
Rad-tolerant parts and a shielding budget are advisable.
```

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```console
./bin/ara1482 serve        # http://127.0.0.1:14820
make check             # tests + demo + chart diff
```

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## API JSON (solo 127.0.0.1)

- `GET /api/health` → `{"ok":true,"agente":"ara1482","porta":14820}`
- `GET /api/demo` → deterministic demo analysis (JSON)
- `POST /api/analyze` → body `{"altitude_km":20200,"inclination_deg":55,"shielding_mm":3,"solar":"active","days":1825}`

## Pruebas

Las pruebas cubren el núcleo y la interfaz trilingüe (diccionarios EN/PT/ES con las mismas claves, selector de idioma y los tres README enlazados).

```console
make test
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:14820`, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar (Python), cero dependencias. Tus datos nunca salen de tu máquina.

## Límites honestos

Aproximación solo educativa — **no** es AP8/AE8, SPENVIS ni análisis de radiación de misión, y no debe calificar hardware de vuelo. Los entornos reales varían con el ciclo solar, tormentas geomagnéticas y trayectoria exacta.

## Licencia

MIT © 2026 allyxzs
