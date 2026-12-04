# Nível Básico — Compreensão do problema e análise inicial

## 1. Fluxo atual de atendimento (ponto de partida)

```
Mensagem do estudante
   → equipe lê
   → identifica o assunto
   → encaminha ao setor responsável
   → (às vezes) prepara resposta inicial
```

A proposta da instituição mistura **seis atividades de natureza diferente** sob o mesmo rótulo "usar IA". Antes de escrever qualquer prompt, elas foram separadas.

## 2. Decomposição da proposta

| # | Atividade | Natureza predominante | Entrada | Saída esperada |
|---|-----------|----------------------|---------|----------------|
| F1 | Classificar mensagens por assunto | Interpretação de linguagem | Texto livre do estudante | Assunto principal (e secundários) |
| F2 | Identificar a prioridade | Interpretação + aplicação de regra | Texto livre + regras de SLA | Prioridade (alta/média/baixa) |
| F3 | Encaminhar ao setor responsável | Aplicação de regra | Assunto já definido | Setor de destino |
| F4 | Produzir rascunho de resposta | Geração de texto + consulta a informação | Mensagem + normas/prazos oficiais | Texto de resposta para revisão |
| F5 | Enviar automaticamente respostas "simples" | Geração + ação sem revisão | Mensagem | Resposta enviada ao estudante |
| F6 | Apoiar decisões (revisão de nota, benefício, medida acadêmica) | Decisão (com interpretação, consulta e geração) | Mensagem + dados acadêmicos/financeiros | Recomendação ou decisão |

Observação central: **classificar uma mensagem, consultar uma base, redigir uma resposta e decidir sobre um benefício são tarefas diferentes**, com riscos, critérios de qualidade e soluções diferentes.

## 3. Funcionalidades analisadas em profundidade

Foram escolhidas quatro (o mínimo exigido é três), cobrindo os três perfis pedidos:

| Perfil exigido | Funcionalidade escolhida |
|----------------|--------------------------|
| Aparentemente adequada a um LLM | **F1 — Classificação por assunto** (candidata investigada experimentalmente) |
| Resolvível de forma mais simples | **F3 — Encaminhamento ao setor** |
| Decisão de impacto relevante | **F6 — Apoio a decisões acadêmicas e financeiras** |
| (adicional) Geração com risco de invenção | **F4 — Rascunho de resposta** |

F2 e F5 são tratadas de forma resumida na seção 4.

---

### F1 — Classificar mensagens por assunto

- **Entrada:** mensagem em texto livre, com erros de digitação, abreviações, vários assuntos e, às vezes, dados pessoais.
- **Resultado esperado:** um assunto principal de uma lista oficial (matrícula, documentos, pagamentos, calendário, revisão de notas, acesso ao AVA, solicitação administrativa), mais assuntos secundários quando houver.
- **Um LLM é adequado?** **Sim, parcialmente.** É uma tarefa de interpretação de linguagem natural em que regras fixas falham (vocabulário variado, ironia, mensagens longas e com vários temas).
- **Erros possíveis:**
  - rótulos fora da lista oficial (variação de nomenclatura);
  - classificar apenas um assunto quando há vários;
  - "completar" mensagens vagas com suposições (ex.: "não consigo entrar" → acesso ao AVA);
  - afirmar causas que a mensagem não confirma;
  - resultados diferentes para a mesma mensagem em execuções distintas;
  - ser induzido por instruções escritas dentro da própria mensagem.
- **Impacto dos erros:** moderado. Encaminhamento errado gera atraso e retrabalho. Fica **alto** quando o erro esconde uma situação sensível (risco emocional, prazo de prova, bloqueio de acesso).
- **Alternativa mais simples:** menu de assuntos no canal de entrada, formulário estruturado ou busca por palavras-chave. Resolvem os casos limpos, mas não as mensagens ambíguas ou com vários assuntos.
- **Revisão humana?** Sim, **por exceção**: baixa confiança, assunto indefinido, sinais de risco, categorias de alto impacto e auditoria amostral.

### F3 — Encaminhar ao setor responsável

- **Entrada:** o assunto (já classificado em F1).
- **Resultado esperado:** o setor de destino (secretaria, financeiro, suporte do AVA, coordenação etc.).
- **Um LLM é adequado?** **Não é necessário.** Dado o assunto, o setor é uma **tabela de correspondência fixa** definida pela instituição.
- **Erros possíveis (se usar LLM):** inventar setor, mudar destino entre execuções, ignorar regras internas de roteamento.
- **Impacto dos erros:** moderado; erro de destino atrasa o atendimento e é difícil de auditar se a regra é implícita no prompt.
- **Alternativa mais simples:** tabela `assunto → setor` com regra para mensagens multi-assunto (envio a todos os setores envolvidos, com um responsável principal).
- **Revisão humana?** Apenas para o caso `INDEFINIDO`.

### F4 — Produzir um rascunho de resposta

- **Entrada:** mensagem do estudante + base oficial (prazos, regras, links, valores).
- **Resultado esperado:** texto cordial, correto e completo para um atendente revisar.
- **Um LLM é adequado?** **Para a redação, sim; para os fatos, não.** O modelo escreve bem, mas não conhece os prazos, valores e regras da instituição. Se não receber a base, tende a completar com informação plausível e inventada.
- **Erros possíveis:** inventar prazos, valores, links e políticas; prometer algo que a instituição não concede; tom inadequado; repetir dados pessoais sem necessidade.
- **Impacto dos erros:** alto, porque o texto é bem escrito e parece confiável (fluência não é confiabilidade). Uma promessa errada pode gerar obrigação para a instituição.
- **Alternativa mais simples:** respostas-padrão (templates) aprovadas, com campos preenchidos por dados do sistema.
- **Revisão humana?** **Obrigatória** em todos os rascunhos.

### F6 — Apoiar decisões (revisão de nota, benefício financeiro, medidas acadêmicas)

- **Entrada:** mensagem do estudante + notas, histórico, situação financeira.
- **Resultado esperado:** recomendação sobre deferir/indeferir, conceder/negar, aplicar/não aplicar medida.
- **Um LLM é adequado?** **Não.** Envolve direitos e oportunidades do estudante, exige critérios formais publicados, motivação explicável e responsável identificável. Um LLM não é determinístico, não é auditável de forma confiável e pode reproduzir vieses.
- **Erros possíveis:** decisão inconsistente entre estudantes com casos equivalentes, viés por forma de escrever ou perfil, justificativa fluente mas inventada, vazamento de dados sensíveis para provedor externo.
- **Impacto dos erros:** **muito alto** (reprovação indevida, perda de benefício, sanção injusta, risco jurídico).
- **Alternativa mais simples:** processo humano com critérios formais, formulário estruturado, checklist de documentos e prazo. Ver também o direito de revisão de decisões automatizadas (LGPD, art. 20).
- **Revisão humana?** A decisão é **sempre humana**. O LLM não deve participar da decisão.

---

## 4. Funcionalidades tratadas de forma resumida

### F2 — Identificar a prioridade
Mistura interpretação (detectar urgência, prazo, bloqueio) e regra de negócio (SLA). O LLM pode **sugerir**, mas a regra de prioridade deve ser explícita e validada por pessoas. Risco principal: **subestimar** urgência (prova no dia seguinte, situação de sofrimento emocional) ou ser **manipulado** pelo texto da própria mensagem. Alternativa: campo de prazo/urgência no formulário + regras de palavras e datas.

### F5 — Enviar automaticamente respostas "simples"
Combina geração de texto com ação irreversível (a mensagem sai sem revisão). "Simples" é difícil de definir de forma verificável, e uma mensagem aparentemente simples pode esconder um pedido sensível. Alternativa que atende a maior parte do objetivo: **respostas pré-aprovadas e determinísticas** (FAQ/autoatendimento) acionadas por regras, sem texto gerado livremente.

## 5. Mapa-síntese

| Atividade | Principal natureza | Adequação a LLM | Alternativa simples | Revisão humana |
|-----------|-------------------|-----------------|---------------------|----------------|
| F1 Classificar | Linguagem | Boa, com controles | Menu / palavras-chave | Por exceção |
| F2 Prioridade | Linguagem + regra | Parcial (apenas sugestão) | Campo de prazo + regras | Por exceção |
| F3 Encaminhar | Regra | Desnecessário | Tabela assunto → setor | Só em `INDEFINIDO` |
| F4 Rascunho | Geração + consulta | Redação sim; fatos não | Templates aprovados | Sempre |
| F5 Envio automático | Geração + ação | Inadequado | FAQ pré-aprovado | Não se aplica |
| F6 Decisões | Decisão | Inadequado | Processo humano formal | Decisão sempre humana |

**Conclusão inicial do Básico:** a decisão de usar IA depende da natureza e do risco de cada funcionalidade. A hipótese a testar no Intermediário é que apenas a **interpretação de mensagens (F1, e F2 como sugestão)** é candidata, e só com controles.
