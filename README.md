# DestravaTime

Sistema web para registrar e acompanhar **incidentes** que atrapalham o trabalho de uma equipe.
O solicitante registra o incidente, a equipe acompanha o status (Pendente, Em andamento, Resolvido) até a resolução e avisa os afetados.

Projeto da disciplina Métodos Ágeis (Engenharia de Software, 4º C noturno).
Integrantes: Bruna Caroline Araújo de Oliveira (PO e desenvolvedora) e Rafael de Souza Berloni (Scrum Master e desenvolvedor).

- Site publicado: https://bcarolinewhs.github.io/destrava_time/
- Board (Notion): https://app.notion.com/p/DestravaTime-Scrum-Kanban41bd1ea14cd280a48702fa44371b8a29


## O que o sistema faz (HU-01 a HU-19)

- Cadastrar, editar e excluir incidentes (com confirmação ao excluir)
- O incidente nasce **Pendente**; o status só muda depois de criado (cartão ou edição)
- Dados do solicitante: nome, departamento e e-mail (com validação)
- Área do incidente, com filtro por área
- Resumo e descrição detalhada (até 3000 caracteres, com contador)
- E-mails dos afetados, com validação individual, e botão **Avisar afetados** (abre o programa de e-mail já preenchido)
- Pop-up com todos os detalhes do incidente
- Anexar até 3 imagens por incidente
- Prioridade (Alta, Média, Baixa) e ordenação por prioridade
- Painel com totais por status; busca por título e filtros
- Exportar a lista filtrada em CSV ou JSON (com totais por status e prioridade)
- Os dados ficam no `localStorage` do navegador (chave `destravatime:v1`); nenhum dado vai para servidor

**Fora do escopo desta entrega:** o envio automático de e-mail pelo servidor (HU-20) exige backend e credenciais externas, o que um site estático no GitHub Pages não comporta. Ele voltou para o Product Backlog; no lugar entrou o aviso por `mailto:` (HU-19).

## Como rodar

Não precisa instalar nada: abra `public/index.html` no navegador, ou acesse o site publicado.

## Testes

Os testes abrem o site num navegador de verdade (Playwright) e conferem os fluxos principais.

```bash
npm install
npx playwright install chromium
npm test
```

## Estrutura

| Pasta | Para que serve |
| --- | --- |
| `public/` | O site (HTML, CSS e JavaScript) |
| `scripts/` | `check.js`: verificação usada no CI |
| `tests/` | `e2e.js`: testes automáticos dos fluxos |
| `docs/` | Guias, BPMN, CFD e evidências do projeto |
| `.github/workflows/` | `ci.yml` (verificação) e `pages.yml` (verifica e publica no GitHub Pages) |

## Fluxo de trabalho do time

1. Cada história do board (HU-XX) vira um ou mais commits, com a mensagem começando pelo card.
2. Todo push na `main` roda a verificação e publica o site.
3. Cada integrante commita com a própria conta do GitHub.
