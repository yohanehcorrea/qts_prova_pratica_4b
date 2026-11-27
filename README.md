# Prova Prática de QTS (4º Bimestre): Ciclo TDD Completo

## Estrutura do Projeto

- `tests/unitarios/biblioteca/test_emprestimo.py`: arquivo onde você escreverá os testes unitários antes do código de produção.
- `app/biblioteca/emprestimo.py`: arquivo que você criará na fase Green para implementar a função `calcular_multa_atraso`.
- `prints/`: pasta onde você salvará as capturas de tela de cada etapa (`Red`, `Green`, `Refactor`, `Novo Red`, `Novo Green` e `Novo Refactor`) mostrando o editor com o código da etapa e o terminal com o resultado do `pytest`.

## Inicialização do Git, Commits Semânticos e Entrega via GitHub

Inicialize o repositório Git local na raiz do projeto:

```bash
git init
git add .
git commit -m "chore: estrutura inicial do projeto"
```

Ao final de cada uma das 6 etapas do TDD, realize 1 commit seguindo o padrão semântico (`test:`, `feat:` ou `refactor:`). Ao concluir, suba o projeto para um repositório público no GitHub e envie o link na entrega. Repositórios com apenas 1 commit único terão desconto de nota.

## Comando para Executar os Testes

No terminal integrado na raiz do projeto, execute:

```bash
uv run pytest -v
```
