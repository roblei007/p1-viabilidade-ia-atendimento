# P1 — Análise de viabilidade de IA no atendimento de uma instituição de ensino digital

**Autor:** Roberto Alves Leite
**Curso:** TrendsIA — Formação em Agentes de Inteligência Artificial

## Recomendação em uma linha

IA **com revisão humana** para classificar assunto e sugerir prioridade (piloto em modo sombra); **sem IA** para encaminhamento; **não implementar agora** rascunho de resposta, envio automático e apoio a decisões.

## Resumo do caso

Uma instituição de ensino digital recebe milhares de mensagens mensais de estudantes (matrícula, documentos, pagamentos, calendário, revisão de notas, acesso ao AVA, solicitações administrativas). Para reduzir o tempo de atendimento, estuda usar IA para classificar, priorizar, encaminhar, redigir respostas, enviar respostas automáticas e apoiar decisões. A direção pediu uma análise técnica **antes** de autorizar qualquer desenvolvimento.

## Objetivo do projeto

Responder à pergunta: **esse problema deveria realmente ser resolvido com IA?** O resultado é uma recomendação técnica por funcionalidade, sustentada por testes com prompts e mensagens fictícias, análise de riscos e comparação com alternativas sem IA.

## Documentos principais

- 📄 **Memorando técnico:** [`MEMORANDO_TECNICO.md`](MEMORANDO_TECNICO.md)
- 🎥 **Vídeo (até 5 min, YouTube não listado):** _[inserir link após publicar]_

## Estrutura dos arquivos

```
.
├── README.md
├── MEMORANDO_TECNICO.md
├── 01-basico/                       # tag p1-basico
│   ├── analise_funcionalidades.md
│   ├── prompt_v1.md
│   └── resultados_v1.md
├── 02-intermediario/                # tag p1-intermediario
│   ├── criterios_avaliacao.md
│   ├── casos_teste.json             # 12 casos + gabarito
│   ├── casos_validacao_externa.json # 6 casos novos (v2 e v3 executadas em 16/12/2026)
│   ├── prompts/                     # v1, v2, v3
│   ├── resultados/                  # saídas originais, métricas e reexecuções suplementares
│   │   ├── reexecucoes_2026-12-16.json # 3 reexecuções pontuais
│   │   ├── reexecucao_integral_2026-12-16.json # 48 execuções (36 internas + 12 externas)
│   │   └── reexecucao_integral_avaliacao_2026-12-16.csv # pontuação suplementar
│   └── analise_resultados.md
├── 03-avancado/                     # tag p1-avancado
│   ├── riscos_mitigacoes.md
│   ├── recomendacao_por_funcionalidade.md
│   └── piloto.md
├── scripts/
│   ├── calcular_metricas.py
│   └── baseline_palavras_chave.py
└── docs/
    └── roteiro_video.md
```

_A estrutura é atualizada a cada nível._

## Tags / releases

| Tag                | Conteúdo                                                                           |
| ------------------ | ---------------------------------------------------------------------------------- |
| `p1-basico`        | Decomposição da proposta, análise de funcionalidades, prompt v1                    |
| `p1-intermediario` | Critérios, 12 casos, prompts v1–v3, resultados, baseline sem IA                    |
| `p1-avancado`      | 15 riscos com mitigações, recomendação por funcionalidade, piloto, memorando final |

## Ferramentas utilizadas

- Claude (Sonnet 5.5) em interface de chat, para apoio ao desenvolvimento e execução dos prompts.
- Git/GitHub para controle de versão.

## Como reproduzir os testes

1. Abra [`02-intermediario/prompts/`](02-intermediario/prompts/) e copie o texto do prompt.
2. Para cada caso de [`casos_teste.json`](02-intermediario/casos_teste.json), substitua `{{MENSAGEM}}` pela mensagem e execute em uma interface de IA (uma conversa nova por caso).
3. Salve as saídas em `02-intermediario/resultados/saidas_vN.json` e avalie com os critérios de [`criterios_avaliacao.md`](02-intermediario/criterios_avaliacao.md), preenchendo `scores.csv`.
4. Rode `python scripts/calcular_metricas.py` (confere K1, K2, K3 e K8 automaticamente).
5. Rode `python scripts/baseline_palavras_chave.py` e, com o argumento `02-intermediario/casos_validacao_externa.json`, o baseline no conjunto externo.

Observação: as saídas incluídas foram geradas pelo Claude em chat (uma execução por caso). Execuções repetidas podem variar.
As reexecuções pontuais e a reexecução integral registradas em `02-intermediario/resultados/` são complementares: não alteram as saídas nem as métricas da suíte original. A execução integral usou Claude Sonnet 5.5 Medium em 36 casos internos (C01–C12, v1–v3) e 12 externos (H01–H06, v2–v3), cada um em conversa nova. A avaliação suplementar está no CSV correspondente.

Na reexecução integral, 15 respostas foram confirmadas pelo botão Copiar do Claude. Nas outras 33, a validação estrutural normalizou apenas as aspas curvas da interface para verificar o JSON; o texto renderizado original foi preservado e não se afirma que essas 33 cópias brutas tenham sido verificadas. A pontuação externa é uma extensão exploratória definida após a execução, não uma rubrica pré-registrada.

## Privacidade

Todas as mensagens são **fictícias**. Nenhum dado real de estudantes foi usado.
