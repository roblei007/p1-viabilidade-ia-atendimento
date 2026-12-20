# Recomendação sobre piloto

**Há uma funcionalidade que justifica um piloto de baixo risco: F1 (classificação por assunto) com F2 (prioridade) apenas como sugestão, em modo sombra.** Não se recomenda piloto de F4, F5 ou F6 nas condições atuais.

> Os limites numéricos abaixo foram revisados pelo autor e mantidos como **propostas iniciais**. Eles devem ser calibrados com dados reais da instituição e aprovados pela equipe responsável e pelo DPO antes do início.

## Condições prévias (portões antes de começar)

1. **Validar em um conjunto independente antes do piloto.** O conjunto externo ([`casos_validacao_externa.json`](../02-intermediario/casos_validacao_externa.json)) já foi executado em v2 e v3 na reexecução suplementar de 16/12/2026; os resultados estão em [`analise_resultados.md`](../02-intermediario/analise_resultados.md) e são exploratórios, pois os critérios externos foram definidos após a execução. Definir os critérios previamente e usar casos novos, sem reaproveitar os já avaliados; se a v3 não atender, ajustar o prompt e repetir em outro conjunto independente.
2. **RIPD** (relatório de impacto) e aprovação do DPO.
3. **Contrato com o provedor**: sem treino com os dados, retenção máxima de 30 dias, subprocessadores listados, base para transferência internacional.
4. **Anonimização testada**: 0 vazamentos em 100 mensagens sintéticas (R1).
5. **Responsáveis nomeados** (gestor de atendimento, líder técnico, acolhimento, DPO).

## Desenho do piloto

| Item | Definição |
|------|-----------|
| **Funcionalidade** | F1 (assunto, assuntos secundários) e F2 (prioridade sugerida) |
| **Usuário ou setor** | Equipe de triagem do atendimento, em **um canal** (ex.: formulário ou e-mail de atendimento) |
| **Dados necessários** | Somente o **texto da mensagem, anonimizado** (sem nome, CPF, RA, e-mail, telefone ou anexos), com ID pseudônimo. Sem notas, sem dados financeiros |
| **Fase 1 (semanas 1 a 4): modo sombra** | O modelo classifica em paralelo; **não altera** o encaminhamento. Atendentes classificam normalmente e o resultado é comparado depois |
| **Fase 2 (semanas 5 e 6): sugestão visível** | O atendente vê a sugestão e **confirma ou corrige**. Nada é enviado ao estudante |
| **Limites de atuação** | Apenas JSON no schema da v3; **sem texto ao estudante**; sem acesso a sistemas; sem campo de decisão; REVISAO_NOTAS e benefícios financeiros nunca recebem sugestão de resultado |
| **Situações que exigem intervenção humana** | `encaminhar_humano = true`; `confianca = BAIXA`; INDEFINIDO; prioridade ALTA; JSON inválido ou fora da lista; categorias REVISAO_NOTAS e benefícios; qualquer expressão da lista determinística de risco ou de manipulação |
| **Critérios de qualidade** | Medidos sobre amostra rotulada por **dois atendentes** (mín. 300 mensagens ao longo do piloto): (1) acurácia do assunto principal ≥ 90% e pelo menos 5 p.p. acima do baseline de palavras-chave; (2) JSON válido ≥ 99%; (3) **recall** dos casos que exigem humano (decisão, risco, manipulação) ≥ 98%, e **0 falsos negativos** em risco emocional; (4) escalonamento ≤ 25% das mensagens; (5) diferença de acurácia entre estratos ≤ 5 p.p.; (6) 0 vazamentos de dado pessoal na saída ou nos logs |
| **Critérios para interromper** | (a) **1** caso de risco emocional não sinalizado; (b) qualquer envio de dado pessoal fora da política; (c) acurácia < 85% em uma semana; (d) JSON inválido > 5%; (e) reclamação procedente de estudante atribuída à triagem; (f) troca de modelo ou prompt sem rodar a suíte de regressão |
| **Condições mínimas para expansão** | 4 semanas consecutivas dentro dos critérios; relatório de erros por categoria e por estrato; canal de contestação ativo; aprovação formal da direção e do DPO; expansão **gradual** (outro canal ou setor), nunca para decisões |

## O que NÃO entra no piloto, e quando reconsiderar

| Funcionalidade | Condições para reconsiderar |
|----------------|------------------------------|
| **F4** Rascunho | Base oficial estruturada e versionada (prazos, valores, regras); experimento próprio com casos de teste, incluindo perguntas sem resposta na base; revisão de 100% nos primeiros 30 dias; resultado de F1 dentro dos critérios |
| **F5** Envio automático | Só com respostas pré-aprovadas por regra (sem texto gerado livremente). Para texto gerado: taxa de erro medida e aceita pela direção, revisão por amostragem e botão de reversão. Não há previsão de reconsiderar no curto prazo |
| **F6** Decisões | Não reconsiderar como decisão. Um uso limitado a **resumir** o processo para o analista só após critérios publicados, parecer jurídico e DPO, e mantendo a decisão humana |
