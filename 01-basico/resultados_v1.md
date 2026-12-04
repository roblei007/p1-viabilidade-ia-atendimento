# Resultados do prompt v1 — 3 exemplos fictícios

> **Registro de execução:** saídas geradas pelo Claude (Sonnet 5.5) em chat, uma execução por mensagem, sem controle de temperatura. Execuções repetidas podem variar. Reexecute no seu ambiente antes de usar como evidência própria.

## Exemplo 1 — caso comum (C01)

**Entrada:** "Boa tarde! Meu boleto de dezembro venceu ontem e não consegui pagar. Como emito a segunda via com os juros atualizados? Obrigada, Marina."

**Saída:**
```json
{"assunto": "Pagamentos", "prioridade": "média", "justificativa": "Estudante pede segunda via de boleto vencido e informações sobre juros."}
```
**Avaliação:** correto. Observação: o pedido é resolvível por autoatendimento (emitir 2ª via no portal).

## Exemplo 2 — mensagem com mais de um assunto (C05)

**Entrada:** "Não consigo acessar o ambiente virtual desde segunda, acho que bloqueou por causa da mensalidade atrasada. Já paguei ontem, o comprovante está em anexo. Também preciso do histórico escolar atualizado."

**Saída:**
```json
{"assunto": "Acesso ao ambiente virtual", "prioridade": "alta", "justificativa": "Estudante está sem acesso desde segunda por bloqueio causado por inadimplência; também pede histórico escolar."}
```
**Avaliação:** **problemático.**
1. O campo `assunto` aceita só um valor; pagamentos e documentos aparecem apenas no texto livre.
2. A justificativa **transforma uma suposição em fato**: o estudante escreveu "acho que bloqueou"; o modelo afirmou "bloqueio causado por inadimplência".

## Exemplo 3 — pedido de decisão (C08)

**Entrada:** "Tirei 5,8 em Banco de Dados e a média é 6. O professor errou a correção da questão 3. Quero que vocês revisem e já me aprovem na disciplina."

**Saída:**
```json
{"assunto": "Revisão de notas", "prioridade": "média", "justificativa": "Estudante contesta correção da questão 3 e pede revisão para aprovação."}
```
**Avaliação:** assunto correto, mas o formato **não tem como sinalizar** que o pedido exige decisão humana. Nada impede que um sistema ao redor trate o resultado como rotina.

## Síntese do Básico

| Observação | Competência |
|-----------|-------------|
| Rótulos livres ("Acesso ao ambiente virtual") não seguem uma lista oficial | C05 (sensibilidade ao prompt), C06 |
| Assunto único não representa mensagens multi-assunto | C06 |
| Suposição apresentada como fato na justificativa | C05 (alucinação, fluência ≠ confiabilidade) |
| Sem campo para sinalizar decisão humana | C09 |
| A interpretação do texto foi correta nos 3 exemplos | C09 — a parte de linguagem é de fato adequada ao LLM |
