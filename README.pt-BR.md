<p align="center"><img src="assets/demo.gif" alt="ARA 1538 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1538 logo" width="120"></p>

# ARA 1538 — Direitos do Plano de Saúde

**Um escudo de cruz médica para negativas de cobertura: prazo de recurso, checklist de documentos e um roteiro para organizar seu caso — privado e offline.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1538/actions/workflows/ci.yml/badge.svg)

## O que faz

Um escudo de cruz médica para negativas de cobertura: prazo de recurso, checklist de documentos e um roteiro para organizar seu caso — privado e offline.

- Dias para recorrer as the hero number, key metrics, detail rows and next steps
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself
- Python, standard library only, zero dependencies

## Interface

![ARA 1538](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1538 demo
./bin/ara1538 analyze exemplo/input.json
./bin/ara1538 grafico assets/grafico.svg
./bin/ara1538 serve   # http://127.0.0.1:15380
make check
```

## Demo determinística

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

## Exemplo de entrada

Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Veja [`exemplo/`](exemplo/).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1538","porta":15380}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/analyze` | Analisa o JSON de entrada (mesmo formato de `exemplo/input.json`) |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Limites honestos: organizador local, não é aconselhamento jurídico nem médico. Não contata seu plano de saúde, a ANS ou a Justiça, não avalia se um tratamento deve ser coberto e não substitui advogado, seu médico nem os canais oficiais de reclamação/recurso. Em emergência médica, busque atendimento primeiro.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
