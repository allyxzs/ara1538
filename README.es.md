<p align="center"><img src="assets/demo.gif" alt="ARA 1538 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1538 logo" width="120"></p>

# ARA 1538 — Derechos del Plan de Salud

**Un escudo de cruz médica ante denegaciones de cobertura: plazo de recurso, lista de documentos y un esquema para organizar tu caso — privado y sin conexión.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1538/actions/workflows/ci.yml/badge.svg)

## Qué hace

Un escudo de cruz médica ante denegaciones de cobertura: plazo de recurso, lista de documentos y un esquema para organizar tu caso — privado y sin conexión.

- Días para recurrir as the hero number, key metrics, detail rows and next steps
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interfaz

![ARA 1538](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1538 demo
./bin/ara1538 analyze exemplo/input.json
./bin/ara1538 grafico assets/grafico.svg
./bin/ara1538 serve   # http://127.0.0.1:15380
make check
```

## Demo determinista

```text
ARA 1538 — Health Plan Rights (demo, 2026-12-18)
headline 20d · status in_progress
- Treatment (fictional demo): MRI with contrast (fictional)
- Appeal deadline: 2027-01-07
- Days left: 20
- Required documents: 2/4 (50%)
- All documents: 3/5
  * Contract / coverage excerpt — required document [missing]
  * Previous exam results — required document [missing]
  * Written denial letter — required document [done]
  * Doctor report and prescription — required document [done]
  * Protocol numbers log — optional document [done]
  * 1. Identify the denial and its stated grounds — appeal outline [open]
  * 2. Attach doctor report, prescription and prior exams — appeal outline [open]
  * 3. Cite the contract clause / coverage-list item — appeal outline [open]
  * 4. Ask for reconsideration before the deadline — appeal outline [open]
  * 5. Keep protocol numbers and copies of everything — appeal outline [open]
actions: request_denial_letter, attach_medical_report, cite_contract, file_appeal, complain_regulator
```

## Ejemplo de entrada

Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Mira [`exemplo/`](exemplo/).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1538","porta":15380}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/analyze` | Analiza el JSON de entrada (mismo formato que `exemplo/input.json`) |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites honestos: organizador local, no es asesoramiento legal ni médico. No contacta a tu plan de salud, regulador ni tribunales, no evalúa si un tratamiento debe cubrirse y no sustituye a abogado, tu médico ni los canales oficiales. En una emergencia médica, busca atención primero.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
