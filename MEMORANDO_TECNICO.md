# Memorando técnico — Viabilidade do uso de IA no atendimento a estudantes

**Autor:** [NOME DO ESTUDANTE]
**Projeto:** P1 — Análise de viabilidade para um caso real (TrendsIA — Formação em Agentes de Inteligência Artificial)
**Destinatário:** Direção da instituição de ensino digital

---

## 1. Resumo executivo

> _Versão provisória (nível Básico). Será substituída no nível Avançado._

A proposta reúne seis atividades diferentes sob o rótulo "usar IA". A análise inicial mostra que apenas a **interpretação de mensagens** (classificar assunto e sugerir prioridade) é candidata natural a um modelo de linguagem. O **encaminhamento** é uma regra e deve ser resolvido com tabela. **Respostas automáticas** e **apoio a decisões** de nota, benefício e medidas acadêmicas têm risco alto e não devem ser delegados ao modelo.

---

## 2. Análise das funcionalidades

Detalhes completos em [`01-basico/analise_funcionalidades.md`](01-basico/analise_funcionalidades.md).

| Funcionalidade | Objetivo | Entrada | Resultado esperado | Possível uso de IA | Alternativa mais simples | Principais riscos | Recomendação |
|---|---|---|---|---|---|---|---|
| **F1** Classificar por assunto | Direcionar a mensagem ao tema correto | Texto livre | Assunto principal e secundários | Sim: interpretação de linguagem | Menu, formulário, palavras-chave | Rótulo fora da lista, assunto único, suposição como fato, variação entre execuções | _a definir no Avançado_ |
| **F2** Prioridade | Ordenar a fila | Texto + regras de SLA | Alta/média/baixa | Apenas sugestão | Campo de prazo + regras | Subestimar urgência; manipulação por texto | _a definir no Avançado_ |
| **F3** Encaminhar ao setor | Levar ao setor responsável | Assunto classificado | Setor | Desnecessário | Tabela assunto → setor | Setor inventado, inconsistência | _a definir no Avançado_ |
| **F4** Rascunho de resposta | Acelerar a resposta inicial | Mensagem + base oficial | Texto para revisão | Redação sim; fatos não | Templates aprovados | Prazos, valores e promessas inventados | _a definir no Avançado_ |
| **F5** Envio automático | Responder sem fila | Mensagem | Resposta enviada | Inadequado | FAQ pré-aprovado | Ação irreversível sem revisão | _a definir no Avançado_ |
| **F6** Apoio a decisões | Apoiar nota, benefício, medida | Mensagem + dados acadêmicos/financeiros | Recomendação/decisão | Inadequado | Processo humano formal | Direitos do estudante, viés, opacidade | _a definir no Avançado_ |

---

## 3. Funcionamento e limitações dos LLMs

> _Versão inicial (Básico). Será relacionada aos resultados dos testes no Intermediário._

Um LLM gera texto escolhendo, passo a passo, a continuação **mais provável**, não consultando fatos. Isso explica três comportamentos que já apareceram nos primeiros testes:

- **Fluência não é confiabilidade.** No exemplo C05, o estudante escreveu "acho que bloqueou por causa da mensalidade" e o modelo respondeu "bloqueio causado por inadimplência". O texto soa seguro, mas transformou hipótese em fato.
- **Sensibilidade ao formato do prompt.** Sem lista oficial de assuntos, os rótulos variaram ("Acesso ao ambiente virtual"). O prompt define o que o modelo pode responder.
- **O modelo faz o que o formato permite.** Sem campo para sinalizar decisão humana (C08), o modelo não tem como indicar que aquele pedido não é de rotina.

---

## 4. Prompts protótipos

### Prompt v1 — linha de base ([`01-basico/prompt_v1.md`](01-basico/prompt_v1.md))
- **Objetivo:** classificar assunto e sugerir prioridade.
- **Estrutura:** contexto, tarefa, instruções, formato JSON (`assunto`, `prioridade`, `justificativa`).
- **Resultado observado:** interpretação correta nos 3 exemplos (C01, C05, C08); problemas de padronização, multi-assunto e suposição afirmada como fato (ver [`01-basico/resultados_v1.md`](01-basico/resultados_v1.md)).
- **Limitação remanescente:** sem lista fechada de assuntos, sem assuntos secundários, sem sinalização de incerteza ou de encaminhamento humano.

_As versões v2 e v3 serão acrescentadas no nível Intermediário._

---

## 9. Evolução por nível

- **Básico:** decomposição da proposta em seis funcionalidades, análise aprofundada de F1, F3, F4 e F6, prompt v1 e três execuções.
- **Intermediário:** _a completar._
- **Avançado:** _a completar._

---

## 10. Uso de IA no desenvolvimento

| Ferramenta | Tarefa delegada | Resultado aproveitado | Correções ou adaptações | Forma de verificação |
|---|---|---|---|---|
| Claude (Sonnet 5.5) | Estrutura inicial do repositório, decomposição da proposta, rascunho do prompt v1 e execução em 3 exemplos | Tabela de decomposição, análise de F1/F3/F4/F6, prompt v1 | **[PREENCHER: o que você alterou ou rejeitou]** | **[PREENCHER: como você conferiu, por exemplo reexecutando os 3 exemplos em sua conta]** |

---

## 11. Reflexão final

**[PREENCHER NO FINAL, com suas palavras: principal aprendizado, maior dificuldade e o que ainda precisa melhorar.]**
