# Guia de Contribuição — Buscador de Cidades Próximas

> **Tipo de projeto:** `Público · Open Source`

## Setup Local

```bash
git clone https://github.com/RobertGFerreira/Buscador_cidades_proximas.git
cd Buscador_cidades_proximas
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1 | Linux/macOS: source .venv/bin/activate
pip install -r requirements_txt.txt  # ou requirements.txt após O3-06
```

## Padrões de Branch e Commit

- Branches: `feature/<escopo>`, `fix/<escopo>`, `docs/<escopo>`.
- Commits: **Conventional Commits** (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`).

## Checklist de PR

- [ ] Respeitar o `RateLimiter` ao consultar APIs públicas
- [ ] Atualizar `README.md` e `CHANGELOG.md` quando alterar parâmetros
- [ ] Não versionar arquivos temporários ou saídas massivas desnecessárias
