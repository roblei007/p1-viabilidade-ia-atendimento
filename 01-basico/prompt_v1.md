# Prompt protótipo v1 — Triagem de mensagens (F1 + sugestão de prioridade)

**Objetivo:** primeira versão, deliberadamente simples, para ter uma linha de base. Contém os quatro elementos mínimos: contexto, tarefa, instruções e formato.

## Texto do prompt

```text
# Contexto
Você auxilia a equipe de atendimento de uma instituição de ensino digital.
Os estudantes enviam mensagens sobre matrícula, documentos, pagamentos,
calendário acadêmico, revisão de notas, acesso ao ambiente virtual e
solicitações administrativas.

# Tarefa
Classifique a mensagem abaixo por assunto e indique a prioridade do atendimento.

# Instruções
- Escolha o assunto que melhor descreve a mensagem.
- Indique a prioridade: alta, média ou baixa.
- Explique em uma frase o motivo da classificação.
- Responda apenas com JSON.

# Formato da resposta
{"assunto": "...", "prioridade": "...", "justificativa": "..."}

# Mensagem do estudante
"""
{{MENSAGEM}}
"""
```

## Como foi executado

- Execução em interface de chat, uma mensagem por vez, sem histórico anterior.
- Apenas **mensagens fictícias** (nenhum dado real de estudantes).
- Os três exemplos do Básico são os casos **C01, C05 e C08** do conjunto completo (`../02-intermediario/casos_teste.json`).
