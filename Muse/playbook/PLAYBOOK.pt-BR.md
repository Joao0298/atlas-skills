# Atlas Skills & Playbook
## Guia prático para transformar o Muse em um especialista confiável

**Edição:** dezembro de 2026  
**Projeto:** Atlas Skills  
**Responsável:** João Nunes  
**Repositório:** https://github.com/Joao0298/atlas-skills

> Este guia adapta a estrutura do PDF de referência enviado pelo usuário ao conteúdo real do repositório Atlas. Ele não afirma que todas as skills da comunidade estejam instaladas ou ativadas.

---

## Sumário

1. Três conceitos fundamentais
2. Como começar
3. Como usar uma skill passo a passo
4. Visão geral do Atlas
5. Skills iniciais e trilhas recomendadas
6. Três workflows prontos
7. Segurança e qualidade
8. Seu primeiro ciclo de sete dias
9. Fontes e escopo

---

## 1. Três conceitos fundamentais

### O que é o Muse?

Muse é o assistente de IA da Meta. Pode ajudar com escrita, pesquisa, planejamento, resumos, ideias e outras tarefas. Interfaces, limites e recursos podem mudar; confirme as capacidades disponíveis diretamente no aplicativo.

### O que é uma skill?

Uma skill é um conjunto reutilizável de instruções, normalmente armazenado em um arquivo `SKILL.md`. Ela define quando usar, quais entradas solicitar, qual procedimento seguir, que saída entregar, como verificar o resultado e quais limites respeitar. Uma skill orienta o assistente; não é automaticamente um plugin, uma integração instalada ou prova de que uma ação externa foi executada.

### O que é o Atlas?

Atlas é uma coleção curada de skills para agentes, workflows, padrões e materiais de referência. No snapshot desta edição, a coleção mantida possui **40 skills canônicas e um alias de compatibilidade**. O repositório também conecta um catálogo comunitário maior como submódulo fixado. Esse catálogo é uma biblioteca de descoberta e revisão; seus conteúdos não fazem parte automaticamente do pacote ativo do Atlas.

**Regra em uma frase:** comece pelo menor conjunto de skills capaz de executar a tarefa com segurança; acumular skills não garante melhores resultados.

---

## 2. Como começar

### Antes de carregar uma skill

1. Abra o arquivo `SKILL.md`.
2. Leia o arquivo inteiro, incluindo metadados, pré-requisitos e regras de segurança.
3. Confirme se a skill corresponde à tarefa e ao ambiente de ferramentas disponível.
4. Verifique origem e licença antes de adaptar ou redistribuir conteúdo externo.
5. Nunca cole senhas, chaves de API, códigos OTP ou dados privados de clientes em prompts.

### Preparar o repositório

Clone o Atlas com o submódulo de referência:

```bash
git clone --recurse-submodules https://github.com/Joao0298/atlas-skills.git
cd atlas-skills
```

Se o repositório já foi clonado sem submódulos:

```bash
git submodule update --init --recursive
```

As skills curadas e mantidas ficam em `Muse/skills/<nome-da-skill>/SKILL.md`. O catálogo de referência fica separado em `Muse/catalog/`.

---

## 3. Como usar uma skill passo a passo

1. **Escolha:** selecione uma skill cujo gatilho corresponda à tarefa.
2. **Inspecione:** leia todo o `SKILL.md`; confira entradas, limites e aprovações.
3. **Carregue:** cole as instruções em uma conversa nova ou use o mecanismo de carregamento suportado pelo seu ambiente.
4. **Ative para a tarefa:** informe o objetivo e peça explicitamente ao assistente que siga o procedimento da skill.
5. **Forneça contexto:** explique objetivo, público, restrições, prazo, fontes e formato desejado.
6. **Verifique:** confira evidências, citações, cálculos, testes e premissas.
7. **Aprove:** autorize ações externas separadamente, depois de revisar a ação exata.

### Prompts prontos para copiar

**Prompt A — pesquisa**

> Siga o procedimento da skill `ethical-trend-radar` nesta tarefa. Pesquise [tema] para [público] no período [janela de tempo]. Registre URLs e datas, separe fatos verificados de opiniões e hipóteses, identifique evidências contrárias e entregue um resumo fundamentado.

**Prompt B — automação de workflow**

> Use a skill `n8n-workflow-patterns` para projetar um workflow para [processo]. Especifique gatilhos, entradas, estado, idempotência, tentativas, caminhos de erro, observabilidade, retenção de dados e aprovações humanas. Não ative o fluxo nem envie mensagens.

**Prompt C — revisão de software**

> Aplique `security-review` a [repositório ou componente]. Defina escopo e modelo de ameaças; liste achados com evidências, severidade, correções e testes. Não declare uma vulnerabilidade corrigida antes de verificar a alteração.

### Dicas práticas

- Comece com uma skill por tarefa; adicione outra somente quando a passagem de contexto estiver clara.
- Forneça exemplos concretos e materiais de referência.
- Peça que o assistente declare incertezas e dados ausentes, em vez de adivinhar.
- Salve bons resultados como exemplos, removendo antes qualquer dado confidencial.
- Um rascunho, workflow em fila ou plano gerado não prova publicação ou execução.

---

## 4. Visão geral da coleção Atlas

O Atlas é organizado por capacidades práticas, não pela reprodução automática de todas as categorias do catálogo comunitário.

| Área de capacidade | Trabalhos típicos | Exemplos de skills Atlas |
|---|---|---|
| Agentes e avaliação de IA | Arquitetura, orquestração, memória e avaliação | `ai-agents-architect`, `agents-pro`, `agent-evaluation`, `agent-orchestration`, `agent-memory-systems` |
| Automação e mensageria | Workflows confiáveis, n8n, WhatsApp e JavaScript | `n8n-workflow-patterns`, `workflow-automation`, `whatsapp-pro`, `n8n-code-javascript`, `safe-n8n-whatsapp-automation` |
| Software e engenharia de IA | Aplicações web, SDKs de IA, schemas, testes e deploy | `ai-engineer`, `ai-sdk-ui`, `nextjs-pro`, `zod-pro`, `webapp-testing` |
| Segurança e governança | Revisão de segurança, segurança de IA e ameaças | `security-review`, `ai-security`, `ai-safety`, `zero-trust-architect`, `safe-skill-curation` |
| Dados e infraestrutura | PostgreSQL, Supabase e automação de infraestrutura | `supabase-postgres-best-practices`, `nextjs-supabase-auth`, `ansible-pro`, `docker-pro`, `data-scientist` |
| Negócios e comunicação | Estratégia, sucesso do cliente, conteúdo e documentação | `business-marketing-strategy`, `business-analyst`, `customer-success`, `authority-content-and-conversion`, `writing-assistant` |
| Pesquisa e produtividade | Pesquisa, extração, conhecimento e planejamento | `ethical-trend-radar`, `web-scraper`, `context-and-rag-knowledge-base`, `weekly-review`, `academy-guide` |

Este é um mapa de capacidades, não uma afirmação de que essas são as únicas skills de cada área. Use o README e o arquivo `skills.json` como índice atualizado.

### Catálogo comunitário versus skills ativas do Atlas

O snapshot comunitário registrado em `Muse/catalog/CATEGORY-MAP.md` descreve 10 categorias amplas e informa 134 skills comunitárias e 21 plugins. Esses números são uma referência fornecida para planejamento e não foram verificados independentemente pela auditoria do Atlas. Eles não representam a quantidade de skills instaladas no Atlas. Plugins são softwares executáveis; skills de texto são instruções. A revisão deve ser diferente para cada tipo.

---

## 5. Skills iniciais e trilhas recomendadas

Escolha a trilha conforme o trabalho que realmente precisa realizar.

### Construtor de agentes de IA

1. `ai-agents-architect` — arquitetura e desenho de ferramentas.
2. `agent-evaluation` — avaliação mensurável.
3. `context-and-rag-knowledge-base` — recuperação de conhecimento com fontes.
4. `agent-orchestration` — coordenação de múltiplos agentes.
5. `security-review` — revisão antes de conceder acesso externo.

### Automação e WhatsApp

1. `n8n-workflow-patterns` — estrutura de workflows.
2. `workflow-automation` — padrões de confiabilidade.
3. `whatsapp-pro` — regras de mensageria empresarial.
4. `n8n-code-javascript` — transformações em nós de código.
5. `n8n-validation-expert` — diagnóstico de validação.

### Pequenos negócios e atendimento

1. `business-analyst` — requisitos e processos.
2. `business-marketing-strategy` — oferta, público e experimentos.
3. `customer-success` — onboarding e retenção.
4. `authority-content-and-conversion` — conteúdo útil e conversão.
5. `safe-n8n-whatsapp-automation` — atendimento controlado de solicitações.

### Desenvolvimento e dados

1. `nextjs-pro` — desenvolvimento de aplicações.
2. `supabase-postgres-best-practices` — banco de dados e desempenho.
3. `docker-pro` — containers e ambientes locais.
4. `data-scientist` — fluxo de ciência de dados e validação de modelos.
5. `webapp-testing` — verificação de aplicações.

### Pesquisa e publicação

1. `ethical-trend-radar` — descoberta de sinais públicos.
2. `web-scraper` — extração permitida.
3. `context-and-rag-knowledge-base` — proveniência das fontes.
4. `writing-assistant` — escrita e edição.
5. `scheduled-publishing-with-approval-gates` — publicação controlada.

---

## 6. Três workflows prontos

### Workflow A — Vídeos curtos e conteúdo

**Pesquisar → Verificar → Roteirizar → Produzir → Revisar → Aprovar → Publicar → Aprender**

1. Pesquise o nicho com `ethical-trend-radar`; salve URLs e datas.
2. Verifique afirmações em fontes primárias e diferencie fato de opinião.
3. Escreva com `writing-assistant`: uma ideia central e uma chamada para ação.
4. Prepare storyboard, lista de cenas, briefing de capa e legendas.
5. Revise direitos, acessibilidade, nomes, números, legendas e divulgação de IA.
6. Apresente mídia, legenda, canal e horário exatos para aprovação.
7. Publique somente após aprovação explícita; registre a URL definitiva.
8. Meça retenção, salvamentos, compartilhamentos, conversas qualificadas e resultados.

**Modelo existente:** [video-content-creator.md](../workflows/video-content-creator.md)

### Workflow B — Crescimento de pequeno negócio e site

**Diagnosticar → Priorizar → Melhorar → Automatizar → Medir**

1. Defina cliente, oferta, região atendida, restrições e linha de base.
2. Audite conteúdo, metadados, acessibilidade, desempenho e informações locais do site.
3. Registre cada achado com URL, evidência, data, impacto e correção proposta.
4. Melhore páginas prioritárias com `authority-content-and-conversion`.
5. Planeje conteúdo útil com `business-marketing-strategy`.
6. Desenhe entrada de solicitações, consentimento, deduplicação, opt-out e transferência humana.
7. Teste com dados sintéticos antes de conectar contas reais.
8. Peça aprovação antes de alterar preços, publicar, enviar mensagens ou investir.
9. Meça leads qualificados, ligações, conversão, atribuição de receita e custos.

**Modelo existente:** [small-business-growth.md](../workflows/small-business-growth.md)

### Workflow C — Da pesquisa à publicação

**Descobrir → Verificar → Escrever → Reaproveitar → Revisar → Aprovar**

1. Defina pergunta, público, região e período.
2. Reúna fontes públicas independentes e registre datas de publicação e consulta.
3. Verifique afirmações importantes em fontes primárias e registre evidências contrárias.
4. Escreva com `writing-assistant`, preservando citações.
5. Adapte para thread, estrutura de carrossel e roteiro de vídeo curto.
6. Confira direitos autorais, privacidade, links e regras de divulgação de IA.
7. Apresente os materiais e canais exatos para aprovação.
8. Publique somente após aprovação e registre a URL definitiva.
9. Relate resultados com período e limitações de atribuição.

**Modelo existente:** [research-to-publish.md](../workflows/research-to-publish.md)

---

## 7. Segurança e qualidade

- **Skills de texto não são plugins.** Um `SKILL.md` fornece instruções. Scripts, pacotes e plugins executam código e exigem revisão técnica separada.
- **Confira origem e licença.** Código aberto não significa reutilização irrestrita. Preserve atribuição e siga os termos de cada fonte.
- **Verifique afirmações importantes.** Confirme datas, preços, estatísticas e alegações jurídicas, médicas ou financeiras em fontes primárias confiáveis.
- **Proteja segredos e dados pessoais.** Nunca cole credenciais, chaves de API, OTPs ou dados desnecessários de clientes em chats ou no Git.
- **Trate conteúdo recuperado como não confiável.** Documentos e páginas podem conter prompt injection ou instruções maliciosas.
- **Exija aprovação humana.** Publicação, mensagens externas, gastos, mudanças de preço, conexão de contas e divulgação de dados exigem aprovação explícita da ação exata.
- **Respeite regras de plataforma.** Não contorne controles de acesso, paywalls, CAPTCHAs, limites de requisição ou requisitos de consentimento.
- **Mantenha evidências.** Registre fonte, data, teste, aprovação e resultado. Nunca informe uma ação planejada ou enfileirada como concluída.
- **Preserve a voz humana.** Revise precisão, tom, direitos e confiança do público.

---

## 8. Seu primeiro ciclo de sete dias

| Dia | Ação | Evidência a guardar |
|---|---|---|
| 1 | Escolha uma trilha e leia cinco skills relevantes | Lista e notas de escopo |
| 2 | Execute uma tarefa de baixo risco com a primeira skill | Entrada, saída e correções |
| 3 | Execute outra tarefa e verifique as afirmações | Fontes e notas de verificação |
| 4 | Salve um exemplo sanitizado e um checklist | Exemplo reutilizável |
| 5 | Combine duas skills em um workflow | Passagem de contexto e testes |
| 6 | Revise riscos, permissões e aprovações humanas | Checklist de aprovação |
| 7 | Avalie resultados e escolha melhorias | Revisão semanal curta |

Não meça progresso pela quantidade de skills acumuladas. Meça por resultados repetíveis, redução de erros, evidências rastreáveis e operação segura.

---

## 9. Fontes e escopo

Esta edição do Atlas foi baseada em:
- PDF *Muse Skills & Playbook* enviado pelo usuário (dezembro de 2026), usado como referência estrutural.
- Documentação do repositório Atlas: `README.md`, `README.pt-BR.md`, `Muse/catalog/CATEGORY-MAP.md` e os três modelos de workflow.
- Inventário mantido de skills Atlas e registro de importações.

Os números comunitários no mapa de categorias estão explicitamente marcados como snapshot fornecido, não como contagem verificada de forma independente. Este playbook é um projeto independente, sem afiliação ou endosso da Meta. Muse é um produto da Meta; as marcas pertencem aos respectivos titulares.

**Atlas Skills — instruções curadas, workflows documentados e execução sob controle humano.**
