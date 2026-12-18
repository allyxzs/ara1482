# ARA 1482 — Particles in Space Lab

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1482 logo">

> Feel the Van Allen belts before your satellite does.

## What it does

A local laboratory for the space particle environment: pick altitude, inclination, aluminium shielding, solar activity and mission duration, and get the belt region, trapped-flux index, dose rate behind shielding, total ionizing dose and single-event risk — with a trilingual dashboard drawn as radiation-belt arcs.

![print](assets/print.png)

## Deterministic offline demo

```console
$ ./bin/ara1482 demo
ARA 1482 Particles in Space Lab — demo (GPS-like orbit, 20200 km)
region=Outer belt (electrons) L=4.17 flux=9.41/10 dose=90.48 mrad/day TID=0.165 krad SEE=high
Rad-tolerant parts and a shielding budget are advisable.
```

## Chart

![grafico](assets/grafico.svg)

## Run it

```console
./bin/ara1482 serve        # http://127.0.0.1:14820
make check             # tests + demo + chart diff
```

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## JSON API (127.0.0.1 only)

- `GET /api/health` → `{"ok":true,"agente":"ara1482","porta":14820}`
- `GET /api/demo` → deterministic demo analysis (JSON)
- `POST /api/analyze` → body `{"altitude_km":20200,"inclination_deg":55,"shielding_mm":3,"solar":"active","days":1825}`

## Tests

Tests cover the core logic and the trilingual interface (EN/PT/ES dictionaries with identical keys, language selector, and the three linked READMEs).

```console
make test
```

## Privacy

Local-first and private: the server binds only to `127.0.0.1:14820`, no external network, no CDN, no telemetry, standard library only (Python), zero dependencies. Your data never leaves your machine.

## Honest limits

Educational approximation only — it is **not** AP8/AE8, SPENVIS or any mission radiation analysis, and must not be used to qualify flight hardware. Real environments vary with solar cycle, geomagnetic storms and exact trajectory.

## License

MIT © 2026 allyxzs
