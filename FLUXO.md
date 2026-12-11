# Fluxo de funcionamento dos agentes

Este é o passo a passo para fazer os agentes funcionarem, testado de ponta a ponta em 10 e 11/12/2026, na Parte 2. Ele mostra quem roda, em que ordem, onde cada coisa fica gravada e como o trabalho chega ao GitHub.

## 1. Visão geral

```mermaid
flowchart TD
    D[Dono responde perguntas] --> R[contexto/respostas-do-dono.md]
    R --> O0[0 · Orquestrador: perguntas, cronograma e briefings]
    O0 --> R1{Rodada 1 em paralelo}
    R1 --> A1[1 · Legalização]
    R1 --> A2[2 · Design]
    R1 --> A4[4 · Compras]
    R1 --> A5a[5 · Financeiro, 1ª versão]
    A1 & A2 & A4 & A5a --> P1[Perguntas da rodada para o dono]
    P1 --> R2{Rodada 2 em paralelo}
    R2 --> A6[6 · Marketing, usa o 2]
    R2 --> A7[7 · Operação, usa o 2 e o 4]
    A6 & A7 --> P2[Perguntas da rodada para o dono]
    P2 --> A5b[5 · Financeiro: fechamento com 2, 4, 6 e 7]
    A5b --> A8[8 · Revisor, contexto limpo]
    A8 --> P3[Decisões finais do dono]
    P3 --> C[0 · Orquestrador consolida o plano]
    C --> PR[Commit, push e PR. O dono faz o merge na main]
```

## 2. Onde cada coisa fica

| O quê | Arquivo | Quem escreve |
|---|---|---|
| Dados do projeto | `contexto/contexto-comum.md` | orquestrador, quando o dono corrige algo |
| Respostas e decisões do dono, que valem mais que todo o resto | `contexto/respostas-do-dono.md` | orquestrador, logo depois de cada resposta |
| Entrega completa de cada agente | `entregas/NN-nome/` | cada agente |
| Resumo de cada agente (é o que os outros leem) | `entregas/resumos/NN-nome.md` | cada agente |
| Andamento | `entregas/STATUS.md` | orquestrador, ao fim de cada etapa |
| Plano final | `entregas/00-orquestrador/plano-90-dias-final.md` | orquestrador |

## 3. Passo a passo de uma rodada

1. **Antes:** confira se toda decisão nova do dono já está em `respostas-do-dono.md`. Os agentes só sabem o que está nos arquivos.
2. **Diga ao dono o que vai rodar e espere o "ok".**
3. **Dispare os agentes da rodada em paralelo.** Use `/orquestrar rodada-1`, ou um por um com `/rodar-agente N`.
4. **Quando cada um terminar:** leia o resumo e marque em `STATUS.md`: ✅ concluído, ⚠️ concluído com pendência.
5. **Junte as "PERGUNTAS PARA O DONO"** de todos os resumos da rodada e pergunte só as que mudam a próxima rodada; as outras viram pendência com data. Grave as respostas.
6. **Faça commit na branch** (`plano/<etapa>`) e **peça ao dono a liberação do push**. Abra o PR; o merge na `main` é sempre do dono.

## 4. Regras aprendidas no teste

| # | O que aconteceu | Regra |
|---|---|---|
| 1 | Os agentes receberam a versão antiga das instruções (Natal, R$ 38 mil), porque o Claude Code carrega os arquivos de `.claude/agents/` **quando a sessão começa**. Eles perceberam e seguiram o arquivo do repositório. | **Depois de mudar um agente, abra uma sessão nova.** Enquanto isso, mande o agente ler o próprio arquivo antes de começar. |
| 2 | Dois agentes pararam no meio porque a conta atingiu o limite de uso de 5 horas. | Rode **no máximo 3 a 4 agentes de uma vez**. Se algum parar, rode-o de novo com `/rodar-agente N` e diga que existe arquivo pela metade para conferir. |
| 3 | O dono decidiu algo depois que um agente já tinha rodado (mobiliário de R$ 20 mil, nome da loja). | Grave a decisão em `respostas-do-dono.md`. **Rode de novo só os agentes afetados**, e o Agente 5 por último, porque ele soma tudo. |
| 4 | O push foi bloqueado por uma verificação automática quando foi feito sem pedir. | **Push só com a liberação do dono, pedida no chat.** Com a liberação, ele funciona. |
| 5 | Os agentes divergem em pequenos números (51% ou 48%, data da gerente, ICMS de 10% ou 16,25%). | O **Revisor (8)** existe para achar isso. Depois dele, rode os ajustes com `/rodar-agente`. |

## 5. Ajustes que ficaram para a próxima rodada

O Revisor apontou estes ajustes. Rode-os quando o dono responder às pendências de 08/01:

- `/rodar-agente 2`: cronograma de instalação v3, com a marcenaria de R$ 20 mil e a vitrine no plano B.
- `/rodar-agente 4`: preço com o ICMS que o contador confirmar, divisão de ~70% Fortaleza e 30% marcas se o ICMS for 16,25%, e outono/inverno só por pronta entrega.
- `/rodar-agente 7`: gerente em 01/02 (não 25/01), metas de março com os feriados e conta de estoque de 48%.
- `/rodar-agente 6`: trocar `[NOME]` em `canais-digitais.md` e `calendario-90-dias.md`.
- `/rodar-agente 5`: por último, com o escopo real da marcenaria, seguro, cofre e nobreak, e o gatilho de contingência em 20/03.

## 6. Durante os 90 dias (rotina com os agentes)

| Quando | O que fazer |
|---|---|
| Toda segunda | Lançar as vendas da semana na planilha do Agente 5. Se a média de vendas por dia ficar abaixo da meta duas semanas seguidas, rodar `/rodar-agente 5`. |
| A cada reposição (quinzenal) | Rodar `/rodar-agente 4` com o relatório de giro do sistema, para decidir o que recomprar. |
| Quando algo mudar (data, preço, fornecedor, equipe) | Corrigir `contexto/` e rodar o agente afetado. |
| Fim de cada mês | Rodar `/rodar-agente 8` (Revisor) e depois `/orquestrar consolidar`. |
