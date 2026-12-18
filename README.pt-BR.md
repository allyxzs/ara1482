# ARA 1482 — Particles in Space Lab

[English](README.md) · **Português** · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1482 logo">

> Sinta os cinturões de Van Allen antes do seu satélite.

## O que faz

Um laboratório local do ambiente de partículas no espaço: escolha altitude, inclinação, blindagem de alumínio, atividade solar e duração da missão e receba região do cinturão, índice de fluxo aprisionado, taxa de dose atrás da blindagem, dose total e risco de evento único — com painel trilíngue desenhado como arcos dos cinturões de radiação.

![print](assets/print.png)

## Demo offline determinística

```console
$ ./bin/ara1482 demo
ARA 1482 Particles in Space Lab — demo (GPS-like orbit, 20200 km)
region=Outer belt (electrons) L=4.17 flux=9.41/10 dose=90.48 mrad/day TID=0.165 krad SEE=high
Rad-tolerant parts and a shielding budget are advisable.
```

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```console
./bin/ara1482 serve        # http://127.0.0.1:14820
make check             # tests + demo + chart diff
```

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## API JSON (só 127.0.0.1)

- `GET /api/health` → `{"ok":true,"agente":"ara1482","porta":14820}`
- `GET /api/demo` → deterministic demo analysis (JSON)
- `POST /api/analyze` → body `{"altitude_km":20200,"inclination_deg":55,"shielding_mm":3,"solar":"active","days":1825}`

## Testes

Os testes cobrem o núcleo e a interface trilíngue (dicionários EN/PT/ES com as mesmas chaves, seletor de idioma e os três READMEs linkados).

```console
make test
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:14820`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão (Python), zero dependências. Seus dados nunca saem da sua máquina.

## Limites honestos

Aproximação apenas educacional — **não** é AP8/AE8, SPENVIS nem análise de radiação de missão, e não deve qualificar hardware de voo. Ambientes reais variam com ciclo solar, tempestades geomagnéticas e trajetória exata.

## Licença

MIT © 2026 allyxzs
