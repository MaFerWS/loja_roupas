# Plano financeiro FINAL (fechamento) — Agente 5 · CFO de bolso

> **Data:** 11/12/2026 · **Rodada:** 2ª (fechamento). Usei os resumos dos Agentes 1, 2, 4, 6 e 7 e as respostas do dono de 10/12. Quando um resumo e o dono discordavam, valeu o dono.
> **Planilha:** `entregas/05-financeiro/plano-financeiro-final.xlsx`. São 15 abas, todas com fórmulas, recalculadas no LibreOffice e sem nenhum erro.
> - Células **amarelas**: premissas que você pode mudar.
> - Células **azuis**: o que você preenche no dia a dia.
> - A aba nova **"O que mudou"** compara a 1ª rodada com esta, número por número.
>
> **Gerador:** `gera_plano_financeiro.py` refaz a planilha do zero (`python3 gera_plano_financeiro.py plano-financeiro-final.xlsx`). A versão da 1ª rodada ficou guardada em `gera_plano_financeiro_rodada1.py`.
>
> **Rótulos dos números:**
> - **PESQUISADO**: tem fonte e data;
> - **ESTIMATIVA**: premissa ainda não confirmada;
> - **DONO**: resposta sua;
> - **CÁLCULO**: sai de uma fórmula;
> - **[PREMISSA]**: suposição prudente minha, a confirmar.

---

## 0. O que mudou em relação à 1ª rodada (leia primeiro)

| | 1ª rodada (10/12) | **Fechamento (11/12)** | Por quê |
|---|---:|---:|---|
| Investimento total | R$ 121.115 | **R$ 153.410 sem cortes** / **R$ 142.239 com cortes (recomendado)** | Agora entram os valores reais dos agentes (detalhe na seção 2) |
| Dinheiro que precisa entrar na empresa | R$ 120.000 | **R$ 150.000** (R$ 120 mil em 04/01 + R$ 30 mil até 01/02) | Com só R$ 120 mil o caixa fica negativo: em março sem os cortes, em abril com os cortes |
| Estrutura interna | R$ 19.771 (teto) | **R$ 27.531**: marcenaria de R$ 20 mil + R$ 7.531 do que não é madeira | Resposta 14 do dono, mais os preços do Agente 2 |
| Adequação do imóvel | R$ 12.500 (teto) | **R$ 17.264** (sem cortes: R$ 22.194) | Drywall, porta, pintura, iluminação, fachada, WC acessível e vitrine |
| Pré-operacional | R$ 6.900 | **R$ 11.450** | Marketing do Agente 6 + **R$ 5.000 da profissional do feed** |
| Legalização | R$ 2.500 | **R$ 4.500** | Topo da faixa provável do Agente 1, já com os equipamentos contra incêndio |
| Gerente começa em | 01/02 | **01/02** (o Agente 7 pedia 25/01) | Resposta 17: você faz sozinho a Viagem 1, em 28/01 |
| Taxa média de cartão e Pix | 2,77% | **2,64%** | Taxas e mix de pagamento do Agente 7 (Pix a 0%) |
| Alíquota do Simples (realista) | 5,49% | **5,70%** | Mínimo indicado pelo Agente 1 |
| ICMS Antecipado (compras de fora do CE) | 13% | **16,25%** [PREMISSA] | Teto da faixa do Agente 1, até o contador confirmar |
| Preço médio / custo médio por peça | R$ 92,40 / R$ 39,16 | **R$ 97,05 / R$ 37,67** | Plano de compras do Agente 4 |
| Ponto de equilíbrio | R$ 22.464/mês = 5,8 vendas/dia | **R$ 21.498/mês = 5,3 vendas/dia = 9,6 peças/dia** | O preço maior e o cartão mais barato pesam mais que o ICMS maior |
| Parte de cada venda que vai para a conta de estoque | 51% | **48%** | Custo das peças menor em relação ao preço |
| Saldo mínimo nos 90 dias | R$ 28,2 mil (pessimista) | **R$ 33,6 mil** (pessimista, 15–21/03), com cortes e R$ 150 mil | Mais gasto, coberto por mais aporte |
| Saldo mínimo até 06/06 | R$ 14,8 mil (pessimista) | **R$ 13,8 mil** (pessimista, 31/05–06/06) | Entram o Outono/Inverno e a compra do Dia das Mães (Agente 4) |
| Lucro em 12 meses, realista | R$ 22,2 mil | **R$ 34,1 mil** (9,9% das vendas) | Margem melhor |
| Reposição | custo vendido, toda semana | **quinzenal, nas datas do Agente 4**, 100% do custo vendido, mínimo de R$ 3.500 em 01/03 | Calendário do Agente 4 |

**Em uma frase:** o plano fica de pé, mas **precisa dos R$ 150 mil inteiros e dos cortes da seção 2.3**. Sem os cortes, passa R$ 3,4 mil do teto e o caixa encosta em R$ 3,7 mil no pessimista no começo de junho.

---

## 1. As 6 coisas que você precisa saber

1. **Investimento recomendado: R$ 142.239**, R$ 7.761 abaixo do teto de R$ 150 mil.
   - Desse total, R$ 31.093 não é gasto: é reserva de imprevistos e capital de giro, dinheiro que fica na conta.
   - **Sem os cortes, o investimento é de R$ 153.410 e passa do teto.**
2. **Os R$ 120 mil não bastam.** Deposite R$ 120 mil em 04/01 e os **outros R$ 30 mil até 01/02**.
   - Com os cortes e só R$ 120 mil, o caixa passa pelos 90 dias raspando: o mínimo é R$ 3,6 mil, em 15–21/03.
   - Depois ele fica **negativo a partir de 05–11/04 no pessimista** (−R$ 1,5 mil) e chega a **−R$ 16,2 mil em 31/05–06/06**. No realista, fica negativo a partir de 12–18/04 e chega a −R$ 10,6 mil.
3. **Com R$ 150 mil e os cortes, o caixa não fica negativo em nenhum cenário até 06/06**, e fica sempre acima do colchão de R$ 10 mil.
   - Nos 90 dias: mínimo de **R$ 33,6 mil (pessimista), R$ 34,2 mil (realista) e R$ 35,0 mil (otimista)**, todos na semana 11 (15–21/03).
   - Até 06/06: mínimo de **R$ 13,8 mil (pessimista, 31/05–06/06)**, R$ 19,4 mil (realista, 10–16/05) e R$ 24,5 mil (otimista).
4. **Ponto de equilíbrio: R$ 21.498 por mês.** Isso dá R$ 854 por dia, R$ 5.125 por semana, **5,3 vendas por dia, ou 9,6 peças por dia**. O pessimista (4 vendas por dia) dá prejuízo todo mês; o realista (7) e o otimista (11) dão lucro.
5. **De cada venda, separe 48% para a conta de estoque**, e não 42%. Os 42% só valiam para a peça vendida a preço cheio, sem frete e sem o ICMS Antecipado.
6. **O ICMS Antecipado come o markup.** Com 16,25% sobre as marcas do Sul, o markup sobre o custo final cai para **2,28×**, abaixo do alvo de 2,3× do Agente 4, que tinha usado 10%.
   - Se o contador confirmar 16,25%, o Agente 4 precisa subir cerca de R$ 5 no preço das peças das marcas do Sul, ou comprar mais em Fortaleza.

---

## 2. Orçamento de investimento (aba **Investimento**)

### 2.1 Resumo por grupo (versão recomendada, com cortes)

| Grupo | Fechamento | Sem cortes | 1ª rodada | Referência (nov/26) |
|---|---:|---:|---:|---:|
| Estoque inicial (peças R$ 25.000 + frete R$ 661 + ICMS R$ 2.180) | 27.841 | 27.841 | 27.788 | 42.000 |
| Estrutura interna | 27.531 | 28.206 | 19.771 | 19.771 |
| Equipamentos | 16.368 | 20.118 | 17.178 | 17.178 |
| Adequação do imóvel | 17.264 | 22.194 | 12.500 | 12.500 |
| Legalização | 4.500 | 4.500 | 2.500 | 2.500 |
| Pré-operacional | 11.450 | 12.250 | 6.900 | 6.900 |
| Folha e contas antes da abertura (jan–fev) | 6.192 | 6.192 | 6.007 | — |
| Reserva de imprevistos (10%) | 7.711 | 8.727 | 5.885 | 5.885 |
| Capital de giro (3 × R$ 7.794 de custo fixo que sai do caixa) | 23.382 | 23.382 | 22.587 | 10.444 |
| **TOTAL** | **142.239** | **153.410** | **121.115** | **117.178** |

- **Gasto de verdade:** R$ 111.146 (total, menos a reserva, menos o capital de giro).
- **Folga no teto de R$ 150 mil:** R$ 7.761.

### 2.2 Mobiliário: o que ficou DENTRO e FORA dos R$ 20 mil da marcenaria

**DENTRO dos R$ 20 mil** [PREMISSA, confirmar com a marcenaria], pago 50% no fechamento (até 12/01) e 50% na entrega (02–05/02):
- painel canaletado;
- cremalheiras, barras, braços e prateleiras;
- araras de chão e arara giratória;
- 2 mesas-ilha;
- nichos de acessórios;
- balcão do caixa com rebaixo acessível;
- tablado da vitrine;
- estantes e bancada do estoque;
- montagem.

Na lista on-line do Agente 2, esses mesmos itens somavam **R$ 18.213**, então os R$ 20 mil são coerentes.

**FORA dos R$ 20 mil, com os preços do Agente 2:**

| Bloco | Item | R$ |
|---|---|---:|
| Estrutura (não é madeira) | Manequins (com corte: 1 plus vira busto) | 3.765 (sem corte: 4.140) |
| | Kit dos 4 provadores: espelhos, cortinas, trilhos, bancos e ganchos | 2.496 |
| | Espelho focal | 550 |
| | Puffs | 420 |
| | Decoração (com corte) | 300 (sem corte: 600) |
| Adequação (não é mobiliário) | Iluminação: luminárias, trilhos, spots, plafons, timer e frete (com trilho em promoção) | 3.624 (sem corte: 4.104) |
| | Eletricista | 1.000 |
| | Drywall do estoque e dos provadores | 4.290 |
| | Porta do estoque | 550 |
| | Pintura de destaque | 900 |
| | Fachada | 4.100 |
| | WC acessível [PREMISSA] | 2.000 |
| | Vitrine: plano B, painel com backlight (com corte) | 800 (plano A, vão + vidro com engenheiro: 5.250) |
| Equipamentos | Cabides de veludo | 877 |

### 2.3 Onde cortar (coluna E da aba Investimento; já aplicados na versão recomendada)

| Corte | Economia | O que você perde |
|---|---:|---|
| Vitrine no **plano B** do Agente 2 (o cômodo vira apoio/estoque e a fachada leva painel com backlight) em vez de abrir o vão com vidro | 4.450 | A vitrine de vidro. Dá para fazer depois, com a loja dando lucro |
| Usar um notebook que você já tenha (Agente 7) | 2.600 | Nada, se ele tiver 8 GB e SSD |
| Lista de cortes do Agente 6 (de R$ 5.500 para R$ 4.700) | 800 | Fotógrafa, parte do impulsionamento, arco de balões menor |
| Nobreak e cofre só em abril | 750 | Proteção nas primeiras semanas |
| Trilho de luz na promoção (Agente 2) | 480 | Nada, se a promoção continuar |
| Copa só com frigobar | 400 | Conforto da equipe |
| 1 manequim plus vira busto | 375 | 1 look plus de corpo inteiro |
| Decoração menor | 300 | Plantas |
| **Total nos itens** | **10.155** | + R$ 1.016 a menos de reserva = **R$ 11.171** |

**Não corte** estoque, provadores, iluminação, ar-condicionado nem o drywall: são eles que fazem a cliente entrar, provar e comprar.

### 2.4 Premissas prudentes que pesam no orçamento (confirmar)

| Premissa | R$ |
|---|---:|
| 2 splits de 24.000 BTU instalados (ninguém confirmou se já existem) | 9.000 |
| WC acessível (só se o alvará exigir, Agente 1) | 2.000 |
| ICMS Antecipado a 16,25% em vez de 13% | +R$ 436 |
| Vaporizador | 350 |
| Copa (com corte) | 400 |
| Profissional do feed somada ao plano do Agente 6 | 5.000 |

---

## 3. Cronograma de desembolso (aba **Desembolso semanal**)

As semanas começam na segunda-feira. Até a conta PJ abrir (29/01, Agente 1), pague da sua conta pessoal **com nota ou recibo em nome da empresa**: o contador lança esse dinheiro como capital integralizado.

| Sem. | Período | Sai (R$) | Principais pagamentos |
|---|---|---:|---|
| 1 | 04–10/01 | 5.395 | **aporte de R$ 120.000**. Manequins e puffs (on-line), honorário do contador, viabilidade, marketing (domínio e designer), anúncio de vaga |
| 2 | 11–17/01 | 26.034 | **sinal da marcenaria (R$ 10.000)**, 1ª metade dos splits (R$ 4.500), iluminação (R$ 3.624), sinal da fachada (R$ 1.722), cabides, Jucec, gráfica, **1ª metade do feed (R$ 2.500)** |
| 3 | 18–24/01 | 7.722 | caixa e TI do Agente 7 (R$ 4.535), 1ª metade do drywall, porta do estoque, certificado digital, exame da gerente |
| 4 | 25–31/01 | 31.261 | **estoque: marcas R$ 13.416 + Viagem 1 R$ 8.520**, 2ª metade dos splits, drywall, pintura, eletricista, INPI e embalagens |
| 5 | 01–07/02 | 14.680 | **aporte de R$ 30.000**. **Saldo da marcenaria (R$ 10.000)**, WC acessível, câmeras e maquininhas, eletricista, copa |
| 6 | 08–14/02 | 3.222 | equipamentos contra incêndio, uniformes, vaporizador, exame da vendedora, contador de janeiro |
| 7 | 15–21/02 | 12.777 | **Viagem 2 (R$ 3.064), frete das marcas (R$ 661), ICMS Antecipado (R$ 2.180)**, saldo da fachada, espelhos e cortinas, Bombeiros, alvará, material |
| 8 | 22–28/02 | 4.413 | inauguração (carro de som, balões, café), **2ª metade do feed**, CDC e placas. **Abre no sábado, 27/02** |
| 9 | 01–07/03 | 3.400 + reposição | salários de fevereiro (dia 6) + **Reposição 1, de R$ 3.500** |
| 10 | 08–14/03 | 1.970 | energia, contador e contas de fevereiro |
| 11 | 15–21/03 | 2.772 + reposição | **O/I, 1ª entrega (R$ 2.500)**, FGTS (antecipado para sex 19/03), Reposição 2 |
| 12 | 22–28/03 | 506 + DAS | frete e ICMS do O/I; **1º DAS (22/03)** |
| 13 | 29/03–04/04 | reposição | Reposição 3 |
| 14–22 | 05/04–06/06 | — | salários (dia 6), contas (dia 10), DAS (dia 20), reposições quinzenais, **O/I 2ª entrega (12–18/04, R$ 3.006)**, **Viagem do Dia das Mães (22/04, R$ 4.200)** |

- **Pico de gastos:** semanas 2 e 4, com R$ 57 mil em 2 semanas.
- **Saldo mínimo nos 90 dias:** semana 11 (15–21/03). Ali coincidem o O/I, a 2ª reposição e o FGTS, antes de o cartão começar a cair.
- **Teste de estresse** (linha "Saldo se a loja NÃO vendesse nada"): mostra até quando o dinheiro aguenta sem nenhuma venda.

---

## 4. Fluxo de caixa dos 90 dias nos 3 cenários (aba **Fluxo de caixa 3 cenários**)

**Como a planilha calcula** (tudo isso está na aba Premissas):
- **Vendas:** vendas por dia da loja madura × sazonalidade × rampa de loja nova. Sazonalidade: fev 0,75, mar 1,00, abr 1,00, mai 1,25. Rampa: fev–mar 70%, abr 85%, depois 100%.
- **Dia da inauguração:** fator 3, sugerido pelo Agente 6.
- **Dias fechados:** domingos, 19/03 e 25/03 (feriados estaduais; o Agente 7 recomenda fechar até a CCT autorizar) e 26/03 (Sexta-feira Santa).
- **Recebimento:**

| Forma de pagamento | % das vendas | Quando o dinheiro cai |
|---|---:|---|
| Dinheiro | 5% | no dia |
| Pix | 20% | no dia |
| Débito | 15% | D+1 |
| Crédito à vista | 25% | D+30 |
| **Parcelado** | **35%** | **em média 4 parcelas: D+30, D+60, D+90 e D+120** |

- **Reposição:** quinzenal (01/03, 15/03, 29/03...), igual ao custo do que vendeu nas 2 semanas anteriores, com frete e ICMS. A 1ª é de no mínimo R$ 3.500 e nenhuma fica abaixo de R$ 1.000 (Agente 4). A regra do Agente 4 é repor 80%; usei 100%, como foi pedido. Mude `FatorRep` para ver a diferença.
- **Compras já combinadas** (Agente 4): O/I de R$ 2.500 + R$ 2.500 (com frete e ICMS) e a viagem do Dia das Mães (R$ 4.200).
- **DAS:** no dia 20 do mês seguinte (ou no dia útil seguinte).
- **Salários e comissões:** no dia 6. A comissão é de 2% sobre 85% das vendas, mais DSR e FGTS.

**Resultado** (versão recomendada, aporte de R$ 150 mil):

| | Pessimista (4/dia) | Realista (7/dia) | Otimista (11/dia) |
|---|---:|---:|---:|
| Saldo mínimo nos 90 dias | **33.622** (15–21/03) | 34.198 (15–21/03) | 34.966 (15–21/03) |
| Saldo em 03/04 (dia 90) | 34.051 | 35.329 | 36.998 |
| Saldo mínimo até 06/06 | **13.829** (31/05–06/06) | 19.437 (10–16/05) | 24.488 (10–16/05) |
| Cartões ainda a receber em 06/06 | 16.852 | 29.491 | 46.342 |
| Estoque a custo em 06/06 | 36.859 | 33.339 | 28.644 |

**Onde e quanto falta, se não seguir a recomendação:**

| Situação | Primeira semana negativa | Pior momento até 06/06 |
|---|---|---|
| R$ 120 mil, **sem cortes** | **01–07/03**: pessimista −R$ 1.140, realista −R$ 75; otimista em 15–21/03 (−R$ 5.189) | pessimista **−R$ 26.326** (31/05–06/06); realista −R$ 20.718 |
| R$ 120 mil, **com cortes** | **05–11/04**: pessimista −R$ 1.477; realista e otimista em 12–18/04 | pessimista **−R$ 16.171** (31/05–06/06); realista −R$ 10.563 |
| R$ 150 mil, **sem cortes** | não fica negativo | pessimista R$ 3.674 (abaixo do colchão de 03/05 a 06/06); realista R$ 9.282 |
| **R$ 150 mil, com cortes (recomendado)** | não fica negativo | pessimista R$ 13.829, sempre acima do colchão |

**Atenção ao estoque no pessimista:** com vendas fracas, a reposição mínima, o O/I e a compra do Dia das Mães fazem o estoque subir de R$ 28 mil para R$ 37 mil. É dinheiro parado em peça. Por isso o plano de contingência (seção 10) corta essas compras.

---

## 5. Antecipação de recebíveis (aba **Antecipação**)

**Quanto custa** (venda de R$ 500 em 4x, parcelado a 4,99% e antecipação a 2,49% ao mês):

| | Quanto entra | Quando | Custo total |
|---|---:|---|---:|
| Sem antecipar | R$ 475,05 | 4 parcelas de R$ 118,76, prazo médio de 75 dias | **5,0%** |
| Antecipando | **R$ 445,48** | amanhã | **10,9%** |

**No plano inteiro** (realista, com `Antecipar` = 1):

| | Sem antecipar | Antecipando tudo |
|---|---:|---:|
| Saldo em 06/06 | R$ 20,7 mil | R$ 40,1 mil |
| Lucro em 12 meses | R$ 34,1 mil | R$ 26,6 mil (−R$ 7,5 mil por ano) |

**Regra:** não antecipe por rotina. Antecipe só quando valerem as 3 condições ao mesmo tempo:
1. o fluxo mostrar o saldo abaixo do colchão;
2. o dinheiro for para salário, imposto ou reposição de peça que já está vendendo;
3. a taxa for menor que a do capital de giro do banco (peça proposta ao BNB, à Caixa, ao BB e às cooperativas).

**Nunca antecipe para fazer retirada.**

**Maquininhas:** a aba compara 7 operadoras com as taxas que o Agente 7 levantou (iDinheiro, 23/11/2026). Custo por mês no realista (R$ 28,3 mil de vendas):

| Operadora | Custo/mês |
|---|---:|
| **InfiniteSmart** | **R$ 659** |
| Ton T3 | R$ 747 |
| SumUp | R$ 768 |
| Stone | R$ 770 |
| PagBank | R$ 823 |
| Mercado Pago | R$ 842 |
| Cielo | R$ 943 |

- Só a Ton publica a taxa de 2x a 5x. Para as outras, a planilha estima por interpolação.
- **Até 05/02, peça proposta por escrito** com: débito, crédito à vista, parcelado de 2x a 5x (cada um), Pix, prazo sem antecipar e se a antecipação é opcional.
- Digite os números na linha "Banco da conta PJ" e a planilha refaz a classificação.
- A InfinitePay costuma pagar tudo no mesmo dia, com a antecipação embutida na taxa. Por isso, compare o custo total, e não só a taxa.

---

## 6. Metas (aba **Metas**)

**Ponto de equilíbrio** (custo fixo de R$ 8.697 por mês com 13º e férias ÷ margem de contribuição de 40,5%):

| Por | R$ | Vendas | Peças |
|---|---:|---:|---:|
| Mês | 21.498 | — | — |
| Semana | 5.125 | — | — |
| **Dia** | **854** | **5,3** | **9,6** |

**Metas do cenário realista** (com sazonalidade e rampa):

| Mês | Vendas/dia | Peças/dia | R$/dia | R$/semana | R$ no mês | Diante do equilíbrio |
|---|---:|---:|---:|---:|---:|---:|
| Mar/27 (24 dias de venda) | **4,9** | 8,8 | 788 | 4.725 | 18.900 | 92% (abaixo, por causa da rampa) |
| Abr/27 | **6,0** | 10,7 | 956 | 5.738 | 23.906 | 112% |
| Mai/27 (Dia das Mães) | **8,8** | 15,8 | 1.406 | 8.438 | 35.156 | 165% |
| Jun/27 (mês "normal") | **7,0** | 12,6 | 1.125 | 6.750 | 29.250 | 132% |

O ticket médio que entra é de **R$ 160,71**: 1,8 peça × R$ 97,05 − 8% de desconto. **Para o Agente 7:** as metas da equipe passam a ser março R$ 18,9 mil, abril R$ 23,9 mil e maio R$ 35,2 mil. Antes eram R$ 19,5 mil, R$ 22,8 mil e R$ 33,5 mil; março caiu por causa dos feriados de 19 e 25/03.

---

## 7. DRE simplificada (aba **DRE**)

Vai de jan/2027 a fev/2028. O pedido falava em "dez/2026 e jan/2027", mas essas datas são do plano antigo.
- Dezembro de 2026 não tem operação: só a viabilidade, paga em janeiro.
- Janeiro e fevereiro de 2027 são a montagem.
- Os 12 meses vão de **mar/2027 a fev/2028**.

| Realista | Jan | Fev | Mar | Abr | Mai | Jun | 12 meses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Faturamento | 0 | 1.772 | 18.900 | 23.906 | 35.156 | 29.250 | **343.689** |
| Margem de contribuição | 0 | 717 | 7.646 | 9.671 | 14.222 | 11.833 | 139.038 |
| Custos fixos (folha + outros) | −550 | −6.356 | −8.697 | −8.697 | −9.297 | −8.697 | −104.964 |
| **Resultado** | **−550** | **−5.639** | **−1.051** | **+974** | **+4.925** | **+3.136** | **+34.074 (9,9%)** |

| Lucro em 12 meses | Valor |
|---|---:|
| Pessimista | **−R$ 25.514** (prejuízo em todos os meses, menos dezembro) |
| Realista | **+R$ 34.074** |
| Otimista | **+R$ 106.861** |

- **Retorno no realista:** o resultado acumulado vira positivo em junho de 2027. O investimento total volta em cerca de 4 anos.
- **Lembrete:** lucro não é dinheiro no caixa. Parte dele está em cartão a receber e em estoque.

---

## 8. Controles do dono: o mínimo, e como preencher

### 8.1 Fechamento de caixa diário (aba **Controle diário de caixa**)

Todo dia, no fechamento, preencha as células **azuis** com o que mostram o sistema e a maquininha:
- troco inicial;
- dinheiro, Pix, débito, crédito à vista e parcelado;
- número de vendas e de peças;
- despesas pagas com o dinheiro da gaveta;
- dinheiro contado.

A planilha calcula sozinha o total, o ticket médio, as peças por venda e a **diferença de caixa**, que fica vermelha se não for zero. Calcula também **quanto separar para a conta de estoque (48%)** e o % da meta do dia.

### 8.2 Planilha semanal (aba **Semanal de vendas**)

Preenche sozinha a partir do diário. **Toda segunda-feira**, olhe a semana anterior:
- faturamento, ticket, peças por venda e margem;
- a situação: "abaixo do equilíbrio" (vermelho), "acima do equilíbrio, abaixo da meta" ou "na meta".

Depois, lance quanto você realmente transferiu para a conta de estoque.

### 8.3 Contas a pagar e a receber (mesma aba)

**A pagar:** lance cada boleto com vencimento e valor. A coluna "dias para vencer" fica laranja nos 7 dias antes e vermelha quando atrasa. Já deixei de exemplo:

| Vencimento | Conta |
|---|---|
| 06/03 | salários de fevereiro |
| 10/03 | energia e contador |
| 20/03 | FGTS |
| **22/03** | **DAS de fevereiro** |
| 06/04 | salários de março |
| 20/04 | DAS de março |

**A receber:** anote o que a maquininha mostra como "a receber".

### 8.4 Conta de estoque

É uma conta PJ separada, ou uma "caixinha" na mesma conta, **só para comprar mercadoria**.
- Todo dia, transfira 48% do que vendeu.
- A reposição sai só dela. Se faltar dinheiro nela, é sinal de que está comprando mais do que vende.

### 8.5 Regra de retirada do dono (calculadora na aba Contas)

- Nada de retirada nos 3 primeiros meses abertos (até 31/05).
- Depois, no máximo **50% do lucro do mês anterior**, e só se a conta movimento continuar acima de (contas dos próximos 30 dias + R$ 10 mil).
- **Nunca tire da conta de estoque**, nem usando antecipação.
- A retirada é distribuição de lucro: da conta PJ para a sua PF, com o contador registrando (Agente 1).

---

## 9. Indicadores (aba **Indicadores**)

| Indicador | Fórmula | Meta | Alerta | Projetado (jun, realista) |
|---|---|---|---|---:|
| Margem bruta | (faturamento − custo das peças com frete e ICMS) ÷ faturamento | ≥ 51% | < 48% | 52,4% |
| CMV | custo das peças com frete e ICMS ÷ faturamento | ≤ 49% | > 52% | 47,6% |
| Markup praticado | preço de etiqueta ÷ custo final | 2,3 a 2,5 | < 2,0 | **2,28 (no limite: ver o ICMS)** |
| Giro do estoque | CMV do ano ÷ estoque médio a custo | ≥ 5 por ano | < 3,5 | 5,9 |
| Dias de estoque | estoque ÷ CMV por dia | ≤ 75 | > 100 | 61 |
| Ticket médio | faturamento ÷ número de vendas | ≥ R$ 160 | < R$ 145 | R$ 160,71 |
| Peças por venda | peças ÷ vendas | ≥ 1,8 | < 1,5 | 1,8 |
| Vendas por m² | faturamento do mês ÷ 129 m² | ≥ R$ 167/m² (equilíbrio) | abaixo disso | R$ 227/m² |
| Ponto de equilíbrio | custo fixo ÷ margem de contribuição | vender acima | 1 mês abaixo | R$ 21.498 |
| Saldo mínimo de caixa | menor saldo no fluxo | ≥ R$ 10 mil | < R$ 10 mil; < 0 | R$ 19.437 |
| Margem líquida | resultado ÷ faturamento | ≥ 8% | < 0 por 2 meses | 10,7% |

Todo mês, lance o seu número real na coluna azul ao lado do projetado.

---

## 10. Plano de contingência: e se, em 31/03, as vendas estiverem no pessimista?

**Gatilho:** março faturar **menos de R$ 13 mil** (o pessimista dá R$ 10,8 mil; o realista, R$ 18,9 mil), ou menos de 3,5 vendas por dia nas 2 últimas semanas de março. A data cai bem: **31/03 é o fim do 1º período de experiência da vendedora**. O da gerente termina em 17/03, e o 2º período dela, em 01/05.

**O que fazer, nesta ordem:**
1. **Segurar as compras** (é o que mais libera caixa no pessimista, onde o estoque iria a R$ 37 mil):
   - viagem do Dia das Mães de R$ 4.000 para R$ 2.000, só a curva A;
   - pedir à marca o adiamento ou a redução da 2ª entrega do O/I (R$ 2.500);
   - reposição a 70% do vendido, só da curva A (`FatorRep` = 70%).
2. **Prazo:** pedir boleto 30/60 dias às fábricas de Fortaleza nas reposições e negociar com as marcas o pagamento no faturamento.
3. **Vender o parado:** a liquidação só pode começar depois de 60 dias (28/04, regra do Agente 4). Antes disso, use kits e a "Lista da Mãe" do Agente 6, sem baixar preço.
4. **Despesas:**
   - marketing de R$ 700 para R$ 400 em abril; preservar o Dia das Mães;
   - não contratar o reforço de maio (R$ 600);
   - rever seguro, internet e sistema (Bling Cobalto a R$ 55).
5. **Equipe:** decidir até **01/05** (fim da experiência da gerente) se a loja segue com gerente + vendedora.
   - Sem gerente, o custo fixo cai cerca de R$ 3.200 por mês, e o equilíbrio cai para cerca de 3,3 vendas por dia.
   - Você já está na loja o tempo todo: é o corte mais forte, e o mais difícil.
6. **Dinheiro novo:** **não há.** Os R$ 150 mil já entraram. Antecipação de cartão só pela regra da seção 5. Empréstimo (BNB, cooperativa) só se as vendas estiverem crescendo 2 meses seguidos.
7. **Linha de parada:** se em **30/06** o faturamento de maio e junho continuar abaixo de R$ 16 mil por mês, mesmo com o Dia das Mães, sente com o contador para decidir entre reduzir a loja (só o dono + 1 vendedora) ou encerrar antes de consumir o capital de giro.

---

## 11. Como ler e mexer na planilha sem quebrar nada (aba por aba)

| Aba | Para que serve | O que você mexe |
|---|---|---|
| **LEIA-ME** | Legenda de cores e lista de abas | nada |
| **O que mudou** | 1ª rodada × fechamento | nada |
| **Premissas** | Todas as hipóteses: vendas, preço, custo, taxas, prazos, ICMS, Simples, reposição, aporte, feriados e sazonalidade | só o amarelo. Ex.: `ICMSEntrada` = 13% se o contador confirmar a base simples; `UsarCortes` = 0 para ver sem cortes; `AporteExtra` e `SemanaAporteExtra` |
| **Investimento** | Total por grupo e detalhe de cada item, com o valor do fechamento (D) e com cortes (E) | colunas D e E quando chegar um orçamento real |
| **Desembolso semanal** | O que sai em cada semana, com o saldo dos 3 cenários | % do sinal e semanas de pagamento (amarelo); marketing por semana no pé da aba |
| **Fluxo de caixa 3 cenários** | Entradas e saídas semana a semana, com o resumo no topo | só a linha "Retirada do dono" (deixe 0) |
| **DRE** | Lucro ou prejuízo de cada mês | nada |
| **Metas** | Equilíbrio e metas | nada |
| **Controle diário de caixa** | Fechamento do dia | as células azuis, todo dia |
| **Semanal de vendas** | Resumo da semana | "Separado de fato" |
| **Contas a pagar e receber** | Boletos, cartões, conta de estoque, retirada | as células azuis |
| **Antecipação** | Custo de antecipar e comparação das maquininhas | as propostas reais |
| **Indicadores** | Painel do mês | seu número real |
| **Custos fixos** | Salários e contas, com início, fim e dia de pagamento | valor e datas (amarelo) |
| **Calendário** | Apoio dia a dia | nada |

**Cuidados:**
- Não apague linhas nem colunas. Para tirar um item, ponha 0 no valor.
- Se o Excel não recalcular, aperte F9.

---

## Fontes (todas já citadas nos resumos dos agentes; nada novo foi pesquisado nesta rodada)

- **Agente 1** (`tributos-simples-e-icms.md`, `checklist-abertura.md`): alíquota do Simples de 5,68%; ICMS Antecipado de 13% a 16,25%; custos de legalização; calendário do DAS e do FGTS.
- **Agente 2** (`lista-mobiliario.md`): preços on-line do Magalu, da MadeiraMadeira e da Telhanorte (10/12/2026); energia de R$ 1.010 por mês.
- **Agente 4** (`calendario-compras.md`): estoque, datas e valores de compra.
- **Agente 6** (`orcamento-marketing.md`): R$ 5.500 por semana e R$ 700 por mês.
- **Agente 7** (`equipamentos-ti.md`, `equipe-e-vaga.md`): taxas das maquininhas (iDinheiro, 23/11/2026; Calculadora Brasil, jun/2026), equipamentos, salários e encargos.
- **Taxa de antecipação** (1,99% a 3,49% ao mês): calculadorabrasil.com.br, jun/2026 (1ª rodada).

---

## RESUMO PARA O ORQUESTRADOR

(O mesmo texto está em `entregas/resumos/05-financeiro.md`.)

## RESUMO PARA O ORQUESTRADOR — Agente 5 · Financeiro · FECHAMENTO (11/12/2026)

1. **O que mudou desde a 1ª rodada:**
   - entraram os valores reais dos Agentes 1, 2, 4, 6 e 7 e as decisões do dono: marcenaria de R$ 20 mil, feed de R$ 5 mil e gerente em 01/02;
   - o investimento subiu de R$ 121.115 para **R$ 153.410 sem cortes**, o que passa R$ 3.410 do teto;
   - o aporte necessário subiu de R$ 120 mil para **R$ 150 mil**;
   - o equilíbrio caiu de 5,8 para **5,3 vendas/dia**, e o lucro do realista em 12 meses subiu de R$ 22,2 mil para **R$ 34,1 mil**.
2. **INVESTIMENTO FINAL RECOMENDADO: R$ 142.239** (com cortes; R$ 7.761 abaixo do teto). Gasto de verdade: R$ 111.146; reserva + capital de giro: R$ 31.093.
   - Por grupo: estoque 27.841 (com ICMS de R$ 2.180) · estrutura 27.531 · equipamentos 16.368 · adequação 17.264 · legalização 4.500 · pré-operacional 11.450 · folha e contas jan–fev 6.192 · reserva 7.711 · giro 23.382.
   - **Cortes (−R$ 11.171), que dependem do ok do dono:** vitrine no plano B (−4.450), notebook do dono (−2.600), cortes do marketing do Agente 6 (−800), nobreak e cofre em abril (−750), trilho em promoção, copa, busto plus e decoração.
3. **R$ 20 mil da marcenaria [PREMISSA]:**
   - DENTRO: canaletado, cremalheiras e barras, araras e giratória, mesas-ilha, nichos, balcão, tablado da vitrine, estantes do estoque e montagem (R$ 18.213 na lista do Agente 2).
   - FORA: manequins 3.765, kit dos provadores 2.496, espelho focal 550, puffs 420, decoração 300, cabides 877.
   - Também fora, por não serem mobiliário: iluminação 3.624, eletricista 1.000, drywall 4.290, porta 550, pintura 900, fachada 4.100, WC acessível 2.000 [PREMISSA], vitrine (plano B) 800.
4. **APORTE:** R$ 120 mil em 04/01 + **R$ 30 mil até 01/02**.
   - Só com R$ 120 mil e com os cortes, o caixa fica negativo a partir de **05–11/04** no pessimista (−R$ 1.477) e chega a **−R$ 16.171 em 31/05–06/06** (realista: −R$ 10.563).
   - Sem os cortes, fica negativo já em **01–07/03** (pessimista −R$ 1.140; até 06/06, −R$ 26.326).
5. **SALDO MÍNIMO DE CAIXA** (recomendado = R$ 150 mil + cortes):
   - nos 90 dias: R$ 33.622 (pessimista) · R$ 34.198 (realista) · R$ 34.966 (otimista), **todos na semana 11 (15–21/03)**;
   - até 06/06: R$ 13.829 (pessimista, 31/05–06/06) · R$ 19.437 (realista, 10–16/05) · R$ 24.488 (otimista);
   - **não fica negativo em nenhum cenário.**
6. **METAS DIÁRIAS:**
   - **Equilíbrio:** R$ 854/dia = R$ 5.125/semana = R$ 21.498/mês = **5,3 vendas e 9,6 peças/dia** (ticket de R$ 160,71).
   - **Realista:**

     | Mês | Vendas/dia | Peças/dia | R$/dia | R$ no mês |
     |---|---:|---:|---:|---:|
     | Março | 4,9 | 8,8 | 788 | 18.900 |
     | Abril | 6,0 | 10,7 | 956 | 23.906 |
     | Maio | 8,8 | 15,8 | 1.406 | 35.156 |
     | Mês normal | 7,0 | 12,6 | 1.125 | 29.250 |

   - **[DEPENDE DE: Agente 7]** atualizar as metas da equipe: março caiu por causa dos feriados de 19 e 25/03.
7. **DRE em 12 meses (mar/27–fev/28):** pessimista −R$ 25.514 · realista +R$ 34.074 (9,9%; acumulado positivo em jun/27) · otimista +R$ 106.861. Margem de contribuição de 40,5%; custo fixo de R$ 8.697/mês.
8. **Premissas usadas:**
   - Simples a 5,7% (mínimo, Agente 1);
   - maquininha a 2,64% no mix (Agente 7); a InfinitePay é a mais barata no realista (R$ 659/mês);
   - **ICMS Antecipado a 16,25% [PREMISSA, teto do Agente 1]**, que deixa o markup em **2,28×**, abaixo do alvo de 2,3× **[DEPENDE DE: Agente 4, rever preço das marcas do Sul; contador, confirmar o %]**.
9. **Regras:**
   - separar **48%** de cada venda para a conta de estoque;
   - não antecipar por rotina (antecipar tudo custa R$ 7,5 mil/ano no realista);
   - nenhuma retirada até 31/05, depois no máximo 50% do lucro do mês anterior;
   - reposição quinzenal = 100% do custo vendido (Agente 4 usa 80%).
10. **Contingência em 31/03** (março < R$ 13 mil):
    - cortar a viagem do Dia das Mães para R$ 2 mil e adiar a 2ª entrega do O/I (no pessimista o estoque iria a R$ 37 mil);
    - repor 70% só da curva A; pedir boleto 30/60;
    - decidir a equipe até 01/05 (fim da experiência da gerente; da vendedora, 31/03);
    - **sem dinheiro novo além dos R$ 150 mil**; linha de parada em 30/06.
11. **Arquivos:** `entregas/05-financeiro/plano-financeiro-final.xlsx` (15 abas, fórmulas, recalculado no LibreOffice, 0 erros) · `plano-financeiro-final.md` · `gera_plano_financeiro.py` (versão final) · `gera_plano_financeiro_rodada1.py` (histórico).

### PERGUNTAS PARA O DONO
1. Aprova os cortes (sobretudo a **vitrine no plano B** e o **notebook próprio**)? Sem eles o investimento passa do teto em R$ 3,4 mil e o caixa encosta em R$ 3,7 mil em junho no pessimista.
2. Confirma colocar os **R$ 150 mil** na empresa: R$ 120 mil em 04/01 e R$ 30 mil até 01/02?
3. O que exatamente a marcenaria entrega nos R$ 20 mil? Inclui estantes de aço, araras de metal, manequins, espelhos ou puffs? Qual a forma de pagamento? (Premissa: 50% no fechamento e 50% na entrega.)
4. Os R$ 5.000 da profissional do feed são um pacote único ou mensal? (Premissa: pacote único, 50% em janeiro e 50% na inauguração, somado ao plano do Agente 6.)
5. Já existem ar-condicionados no imóvel? (Premissa: não; R$ 9.000.)
6. O contador confirma o **% do ICMS Antecipado** (13% ou 16,25%) e se a loja pode se credenciar para pagar no dia 20?
7. Em qual banco vai abrir a conta PJ, para pedir a proposta de maquininha e de capital de giro?
