# Plano financeiro — 1ª rodada (Agente 5 · CFO de bolso)

> **Data:** 10/12/2026 · **Rodada:** 1ª. Ainda não existem os resumos dos agentes 2, 4 e 6, então esta rodada usa as estimativas do `contexto-comum.md` corrigidas pelas `respostas-do-dono.md`.
> **Planilha:** `entregas/05-financeiro/plano-financeiro-rodada-1.xlsx`. São 14 abas, todas com fórmulas. As células **amarelas** são premissas que você pode mudar; as **azuis** são o que você preenche no dia a dia.
> **Gerador:** `entregas/05-financeiro/gera_plano_financeiro.py`. Ele refaz a planilha do zero e vai servir de base para a rodada de fechamento.
> Cada número traz um destes rótulos: **PESQUISADO** (com fonte e data), **ESTIMATIVA** (premissa), **DONO** (resposta sua) ou **CÁLCULO** (sai da fórmula).

---

## 0. As 5 coisas que você precisa saber

1. **O investimento total é de R$ 121.115.** Fica R$ 1.115 acima do mínimo que você tem (R$ 120 mil) e R$ 28.885 abaixo do teto (R$ 150 mil). Desse total, R$ 28.472 não são gastos: são a reserva de imprevistos e o capital de giro, que ficam guardados na conta.
2. **O caixa não fica negativo em nenhum cenário até 06/06/2027.** Isso vale com aporte de R$ 120 mil na semana 1.
   - Nos 90 dias, o saldo mínimo fica entre **R$ 28,2 mil (pessimista) e R$ 29,6 mil (otimista)**. Ele acontece na semana 12, de 22 a 28/03/2027.
   - Até 06/06, o menor saldo é **R$ 14,8 mil no pessimista**, R$ 19,3 mil no realista e R$ 24,9 mil no otimista.
3. **O ponto de equilíbrio quase dobrou:** passou de R$ 12.373 para **R$ 22.464 por mês**. Isso dá **5,8 vendas por dia, ou 10,4 peças por dia**. Os motivos:
   - a gerente CLT;
   - o desconto médio de 8%;
   - o frete e o ICMS de entrada, que o plano antigo não contava.

   Com isso, o cenário pessimista (4 vendas por dia) **dá prejuízo todo mês**, e o realista (7 por dia) fica pouco acima do equilíbrio.
4. **A gerente é a decisão que mais pesa.** Sem ela, o equilíbrio cai para 3,6 vendas por dia. Com uma 2ª vendedora no lugar dela (R$ 1.800), cai para 5,2 vendas por dia. A escolha é sua (veja a seção 10).
5. **De cada venda, separe 51% para a conta de estoque, e não 42%.** Os 42% só valem para a peça vendida a preço cheio, sem frete e sem ICMS de entrada.

---

## 1. O que mudou em relação ao plano de referência (novembro/2026)

| Item | Plano de nov/2026 | Agora (1ª rodada) | Por quê |
|---|---|---|---|
| Período | 03/11 a 31/01, abertura em 28/11, com Natal | **04/01 a 03/04/2027, abertura em 27/02/2027**, sem Natal | resposta 4 do dono |
| Estoque inicial | R$ 42.000 | **R$ 25.000** + frete + ICMS de entrada = R$ 27.788 | resposta 5 |
| Equipe | 1 vendedora | **gerente + vendedora CLT**, contratadas antes da abertura para treinar | resposta 6 |
| Custo fixo mensal | R$ 5.222 | **R$ 8.432** com 13º e férias provisionados (R$ 7.529 saem do caixa todo mês) | gerente e contas revistas |
| Ponto de equilíbrio | R$ 12.373/mês, cerca de 3,5 vendas/dia | **R$ 22.464/mês, cerca de 5,8 vendas/dia** | custo fixo maior e margem menor |
| Lucro em 12 meses no realista | R$ 57.519 | **R$ 22.204** (mar/27 a fev/28) | idem |

Duas observações sobre o que foi pedido ao Agente 5:
- O pedido fala em "DRE de dez/2026 e jan/2027", mas essas datas são do plano antigo. Como a loja abre em 27/02, fiz o DRE de **jan/2027 a fev/2028**: janeiro e fevereiro são a montagem, e março e abril são os dois primeiros meses cheios de venda.
- O fluxo semanal vai até **06/06/2027**, e não só até 03/04. Dentro dos 90 dias existem apenas 5 semanas de vendas, e sem esse prazo maior não daria para ver o Dia das Mães nem as parcelas do cartão começando a cair.

---

## 2. Orçamento de investimento (aba **Investimento**)

| Grupo | Rodada 1 | Referência | Diferença | Quem detalha (teto) |
|---|---:|---:|---:|---|
| Estoque inicial (peças R$ 25.000 + frete R$ 1.000 + ICMS de entrada R$ 1.788) | 27.788 | 42.000 | −14.213 | Agente 4 (ICMS: Agente 1) |
| Estrutura interna (provadores, araras, balcão, estoque, manequins, espelhos) | 19.771 | 19.771 | 0 | Agente 2 |
| Equipamentos (2 ar-condicionados, PDV, maquininhas, câmeras, som, utensílios) | 17.178 | 17.178 | 0 | Agentes 2 e 7 |
| Adequação do imóvel (iluminação, fachada, drywall, pintura, elétrica) | 12.500 | 12.500 | 0 | Agente 2 |
| Legalização | 2.500 | 2.500 | 0 | Agente 1 |
| Pré-operacional (inauguração, sacolas, viagens, uniformes, exames, material) | 6.900 | 6.900 | 0 | Agentes 4, 6 e 7 |
| **NOVO:** folha e contas antes da abertura (jan–fev) | 6.007 | — | +6.007 | Agente 7 |
| Reserva de imprevistos (10% da estrutura, equipamentos, adequação, legalização e pré-operacional) | 5.885 | 5.885 | 0 | — |
| Capital de giro (3 meses × R$ 7.529 de custo fixo que sai do caixa) | 22.587 | 10.444 | +12.143 | — |
| **TOTAL** | **121.115** | **117.178** | **+3.937** | |

**Leitura:** o estoque caiu R$ 14 mil. Em compensação, a equipe maior custa mais antes de abrir (R$ 6 mil) e exige um capital de giro maior (R$ 12 mil a mais).

**Tetos de gasto por frente** (cada agente devolve o valor real na 2ª rodada):

| Agente | Teto | O que entra |
|---|---:|---|
| 2 · Design | **R$ 42.071** | estrutura R$ 19.771 + adequação R$ 12.500 + ar-condicionado R$ 9.000 + som R$ 800 |
| 4 · Compras | **R$ 26.800** | peças R$ 25.000 + frete R$ 1.000 + viagens R$ 800 |
| 1 · Legalização | **R$ 2.500** | mais a confirmação do ICMS de entrada (R$ 1.788 reservados) |
| 6 · Marketing | **R$ 4.700** antes de abrir | inauguração R$ 3.500 + sacolas e etiquetas R$ 1.200; depois, **R$ 700/mês** |
| 7 · Operação | **R$ 8.778** | equipamentos de caixa e segurança R$ 7.378 + uniformes, exames e material R$ 1.400; folha: gerente R$ 2.500, vendedora R$ 1.800, comissão de 2%; sistema R$ 120/mês |

**Se for preciso caber nos R$ 120 mil** (faltam R$ 1.115), estas são as opções, da mais fácil para a mais difícil:
1. Fachada mais simples: de R$ 4.000 para R$ 3.000 (−R$ 1.000).
2. Manequins: de 6 para 3 bustos, mais um manequim de corpo inteiro na vitrine (−R$ 1.000).
3. Som ambiente: usar caixa Bluetooth no começo (−R$ 600).
4. Capital de giro de 2,5 meses em vez de 3 (−R$ 3.760). Esta só vale se as outras não bastarem, porque é o seu colchão.

**Não corte** estoque, provadores nem iluminação: são eles que vendem.

---

## 3. Cronograma de desembolso (aba **Desembolso semanal**)

As semanas começam na segunda-feira. Os valores abaixo são o que sai da conta, sem contar as vendas:

| Semana | Período | Sai (R$) | Principais pagamentos |
|---|---|---:|---|
| 1 | 04–10/01 | 0 | **aporte de R$ 120.000** |
| 2 | 11–17/01 | 12.000 | sinal de 50% do mobiliário, sinal da iluminação e do drywall, CNPJ, contador |
| 3 | 18–24/01 | 3.100 | sinal da fachada, elétrica, alvará |
| 4 | 25–31/01 | 6.000 | sinal do ar-condicionado, saldo do drywall |
| 5 | 01–07/02 | 19.950 | **compra das marcas (R$ 13.750)**, frete, iluminação, pintura, exames, viagem |
| 6 | 08–14/02 | 25.088 | **saldo do mobiliário**, ar-condicionado, PDV, câmeras, ICMS de entrada, sacolas, contador de janeiro |
| 7 | 15–21/02 | 18.099 | **compra em Fortaleza (R$ 11.250)**, fachada, som, uniformes |
| 8 | 22–28/02 | 2.950 | saldo da inauguração, material de consumo. **Abre no sábado, 27/02** |
| 9 | 01–07/03 | 3.400 | **salários de fevereiro** (pagos no dia 6) |
| 10 | 08–14/03 | 1.785 | energia, contador e demais contas de fevereiro |
| 11 | 15–21/03 | 272 | FGTS de fevereiro (dia 20) |
| 12–13 | 22/03–04/04 | 0 | só reposição e sacolas, que dependem de venda |

Somando a reposição, o DAS e as comissões do cenário realista, as semanas 9 a 13 pagam entre R$ 2.000 e R$ 4.100 por semana.

- **Pico de gastos:** semanas 5 a 7 (01 a 21/02), com **R$ 63 mil em 3 semanas**. Antes disso, o CNPJ e a conta PJ precisam estar abertos (Agente 1).
- **Saldo mínimo nos 90 dias:** **R$ 28.169 no pessimista, na semana 12 (22–28/03)**. No realista é R$ 28.771 e no otimista, R$ 29.568, na mesma semana.
- **Teste de estresse:** mesmo se a loja não vendesse nada, o caixa só ficaria abaixo do colchão de R$ 10 mil na semana 22 (31/05 a 06/06), com R$ 8,0 mil.

> **[PREMISSA] Pagamentos de janeiro antes do CNPJ:** se o CNPJ não sair até a semana 2, os sinais de janeiro saem da sua conta pessoal. Nesse caso, guarde recibo e nota em nome da empresa e o contador lança esse dinheiro como capital integralizado. É a única forma de não misturar os dois bolsos.

---

## 4. Fluxo de caixa de 90 dias nos 3 cenários (aba **Fluxo de caixa 3 cenários**)

**Como a planilha calcula:**
- **Vendas por dia** = cenário (4, 7 ou 11) × sazonalidade do mês × rampa de loja nova. A sazonalidade é ESTIMATIVA: fev 0,75; mar 1,00; abr 1,00; mai 1,25. A rampa é 70% no 1º mês (fevereiro e março), 85% no 2º (abril) e 100% depois.
- **Dias de venda:** só segunda a sábado; os feriados nacionais da aba Premissas contam como loja fechada.
- **Quando o dinheiro cai:**

| Forma de pagamento | Parte das vendas | Quando cai na conta |
|---|---:|---|
| Dinheiro | 10% | no dia |
| Pix | 25% | no dia |
| Débito | 15% | D+1 |
| Crédito à vista | 15% | D+30 |
| Crédito parcelado | 35% | média de 4 parcelas, de 30 em 30 dias |

  Ou seja: **uma venda parcelada feita em março só termina de entrar em julho**.
- **Reposição:** a cada semana, compra-se o custo do que foi vendido na semana anterior, mais frete e ICMS de entrada.
- **DAS:** pago no dia 20 do mês seguinte.
- **Salários e comissões:** pagos no dia 6 do mês seguinte; o FGTS, no dia 20.
- **Gerente e vendedora:** contratadas em 01/02 e 15/02.

**Resultado** (aporte de R$ 120 mil, sem antecipar recebíveis e sem retirada do dono):

| | Pessimista (4/dia) | Realista (7/dia) | Otimista (11/dia) |
|---|---:|---:|---:|
| Saldo mínimo nos 90 dias | R$ 28.169 (sem. 12) | R$ 28.771 (sem. 12) | R$ 29.568 (sem. 12) |
| Saldo em 03/04 (dia 90) | R$ 29.018 | R$ 30.256 | R$ 31.902 |
| Saldo mínimo até 06/06 | R$ 14.798 (sem. 22) | R$ 19.317 (sem. 22) | R$ 24.894 (sem. 22) |
| Cartões ainda a receber em 06/06 | R$ 14.283 | R$ 24.995 | R$ 39.278 |
| Faturamento em março, abril e maio | 11,1 / 13,0 / 19,1 mil | 19,5 / 22,8 / 33,5 mil | 30,6 / 35,8 / 52,6 mil |

**Como ler esta tabela:**
- **Por que o caixa cai até no otimista?** Vender mais exige mais dinheiro parado. A reposição sai na semana seguinte à venda, mas 35% da venda só termina de entrar em 4 meses. Em 06/06, o otimista tem R$ 39 mil "presos" na maquininha. Isso não é prejuízo: é capital de giro trabalhando. É por isso que o capital de giro reservado tem de ser grande.
- **Pessimista depois de junho (estimativa feita a partir do DRE):** a loja perde cerca de R$ 2 mil por mês. Sem nenhuma ação, o caixa fica abaixo do colchão de R$ 10 mil por volta de julho ou agosto de 2027 e tende a zerar perto de janeiro de 2028, quando entram o 13º e o mês fraco. Por isso o plano de contingência (seção 9) tem um gatilho em 31/03.

---

## 5. Antecipação de recebíveis (aba **Antecipação**)

**O que é:** a maquininha paga hoje as parcelas que cairiam nos próximos meses e cobra juros por mês antecipado.

**Quanto custa** (venda de R$ 500 em 4x):
- Taxa do parcelado de 5,5%: entram R$ 472,50, em 4 parcelas de R$ 118,13 (prazo médio de 75 dias).
- Antecipando, a 2,49% ao mês: o custo é R$ 29,41 e entram **R$ 443,09 amanhã**.
- No total, você paga **11,4% da venda** (taxa mais antecipação), contra 5,5% se esperar.

**Efeito no plano inteiro** (testado na planilha, colocando 1 em "Antecipar"):

| | Sem antecipar | Antecipando tudo |
|---|---:|---:|
| Saldo em 06/06, cenário realista | R$ 19,3 mil | **R$ 31,8 mil** |
| Lucro em 12 meses, cenário realista | R$ 22,2 mil | **R$ 15,0 mil** (−R$ 7,2 mil) |
| Ponto de equilíbrio | 5,8 vendas/dia | **6,15 vendas/dia** |

**Regra:** **não antecipe por rotina.** Antecipe só quando as três condições valerem ao mesmo tempo:
1. o fluxo da semana mostrar saldo abaixo do colchão de R$ 10 mil;
2. o dinheiro for para pagar reposição de peça que já está vendendo, salário ou imposto;
3. a taxa da antecipação for menor que a do capital de giro do banco. A planilha usa 2,5% ao mês como ESTIMATIVA; peça proposta ao BNB, à Caixa, ao BB e às cooperativas.

**Nunca antecipe para fazer retirada.** O cheque especial (cerca de 8% ao mês, ESTIMATIVA) é proibido.

**Comparar maquininhas:** a aba traz débito, crédito à vista, 2x, 12x e antecipação de 7 operadoras.

| Operadora | Débito | Crédito à vista | 2x | 12x | Antecipação |
|---|---:|---:|---:|---:|---:|
| Ton | 1,39% | 2,29% | 3,49% | 8,99% | 1,99% |
| Stone | 1,74% | 2,69% | 3,79% | 9,89% | 2,49% |
| Rede | 1,69% | 2,79% | 3,89% | 10,29% | 2,69% |

PESQUISADO em calculadorabrasil.com.br, "Atualizado Junho 2026". As outras quatro operadoras estão na aba.

A planilha estima a taxa das 4 parcelas e calcula **quanto cada maquininha custaria por mês na sua loja**: no realista, vai de cerca de R$ 586 (Ton) a R$ 757 (PagSeguro). Antes de escolher, peça a cada operadora (e ao seu banco):
- a taxa de **cada** parcela, de 2x a 5x;
- o prazo sem antecipar;
- se a antecipação automática é opcional;
- se há aluguel;
- a taxa do Pix;
- em qual banco o dinheiro cai.

Digite os números na linha "Banco local" e a planilha recalcula a comparação.

---

## 6. Metas (aba **Metas**)

**Ponto de equilíbrio refeito:**
- custo fixo de R$ 8.432;
- margem de contribuição de **37,5%** = 100% − peças 46,1% − frete/ICMS 5,1% − Simples 5,5% − cartão 2,8% − comissão e sacolas 3%.

| Meta | R$/mês | R$/semana | R$/dia | Vendas/dia | Peças/dia |
|---|---:|---:|---:|---:|---:|
| **Equilíbrio (lucro zero)** | 22.464 | 5.320 | 887 | **5,8** | **10,4** |
| Realista, mês normal | 27.135 | 6.427 | 1.071 | 7,0 | 12,6 |
| Pessimista | 15.505 | 3.672 | 612 | 4,0 | 7,2 |
| Otimista | 42.640 | 10.099 | 1.683 | 11,0 | 19,8 |

**Metas mês a mês do realista** (com sazonalidade e rampa de loja nova):

| Mês | Vendas/dia | Peças/dia | R$/dia | R$/semana | R$/mês | Em relação ao equilíbrio |
|---|---:|---:|---:|---:|---:|---:|
| mar/27 | 4,9 | 8,8 | 750 | 4.499 | 19.494 | 85% (mês de rampa, prejuízo esperado de cerca de R$ 1,1 mil) |
| abr/27 | 6,0 | 10,7 | 910 | 5.463 | 22.761 | 103% |
| mai/27 | 8,8 | 15,8 | 1.339 | 8.033 | 33.472 | 151% (Dia das Mães) |
| jun/27 | 7,0 | 12,6 | 1.071 | 6.427 | 27.849 | 121% |

**Tradução para a equipe:** em março, **5 clientes comprando por dia, cada uma levando quase 2 peças**. Em abril, 6 clientes. Em maio, 9 clientes.

O ticket médio esperado é de **R$ 153** depois do desconto (R$ 166 na etiqueta). Se o ticket ou as peças por venda caírem, a meta em número de clientes sobe.

---

## 7. DRE simplificada (aba **DRE**)

**Os primeiros meses do cenário realista:**

| | fev/27 (montagem + 1 dia) | mar/27 | abr/27 | mai/27 | 12 meses (mar/27–fev/28) |
|---|---:|---:|---:|---:|---:|
| Faturamento | 562 | 19.494 | 22.761 | 33.472 | 328.721 |
| Resultado do mês | −5.960 | −1.115 | +111 | +4.132 | **+22.204 (6,8%)** |

**Os 12 meses nos três cenários:**

| Cenário | Faturamento em 12 meses | Lucro em 12 meses | Simples efetivo |
|---|---:|---:|---:|
| Pessimista | R$ 187.840 | **−R$ 28.131** | 4,1% |
| Otimista | R$ 516.561 | **+R$ 85.873** | 6,8% |

**Como ler o DRE**, de cima para baixo:
- venda de etiqueta − descontos = **faturamento**;
- − imposto e taxas = **receita líquida**;
- − custo das peças, frete e ICMS = **lucro bruto**;
- − comissão e sacolas = **margem de contribuição**;
- − folha e contas = **resultado**.

**Lucro não é dinheiro no caixa.** O caixa está no fluxo. O DRE inclui a provisão de 13º e férias, que ainda não saiu da conta, e não inclui as parcelas a receber.

**Payback no realista:** cerca de 5 anos, contra 20 meses no plano antigo. Parte do investimento (estoque e capital de giro) volta se a loja fechar, mas o sinal é claro: **com a equipe atual, a loja precisa vender 7 ou mais por dia para valer a pena.**

---

## 8. Controles do dono — o mínimo, e como preencher

### 8.1 Fechamento de caixa diário (aba **Controle diário de caixa**)
**Quando:** todo dia, às 17h (aos sábados, às 14h). Leva 10 minutos. Já existe uma linha para cada dia de loja aberta até fev/2028.
1. De manhã, anote o **troco inicial** (sugestão: R$ 200 a R$ 300 em notas pequenas).
2. No fechamento, tire o relatório da maquininha e do sistema e lance o total do dia em **dinheiro, Pix, débito, crédito à vista e crédito parcelado**.
3. Lance o **nº de vendas** (clientes que compraram) e o **nº de peças**.
4. Se pagou algo com dinheiro da gaveta (um café, um frete), lance em "despesas pagas com dinheiro da gaveta" e guarde o recibo.
5. Conte o dinheiro da gaveta e lance em "dinheiro contado". Se a coluna **Diferença** ficar vermelha, conte de novo e anote o motivo.
6. A planilha mostra o **valor a SEPARAR** para a conta de estoque (51% do vendido). Transfira esse valor no mesmo dia ou, no máximo, toda segunda-feira.
7. A coluna **% da meta** fica laranja quando o dia fica abaixo da meta realista. Um dia ruim não é alarme; três seguidos são.

### 8.2 Planilha semanal (aba **Semanal de vendas**)
Preenche sozinha a partir do controle diário. **Toda segunda-feira**, olhe a semana anterior:
- faturamento;
- ticket médio;
- peças por venda;
- margem bruta;
- meta da semana;
- equilíbrio da semana.

A **Situação** diz uma de três coisas: "ABAIXO DO EQUILÍBRIO" (vermelho), "acima do equilíbrio, abaixo da meta" ou "na meta". Lance também quanto separou de fato para o estoque.

### 8.3 Contas a pagar e a receber (aba **Contas a pagar e receber**)
- **A pagar:** cada boleto vira uma linha com vencimento, valor e "Pago? S/N". O resumo mostra o total atrasado, o que vence em 7 dias e o que vence em 30 dias. Já deixei de exemplo salários, energia, contador, FGTS e DAS.
- **A receber:** anote o que a maquininha mostra como "a receber".

### 8.4 Conta de estoque
- Abra **duas contas PJ**: uma de **movimento**, para vendas e contas, e uma de **estoque**, só para comprar mercadoria.
- Toda semana, transfira para a conta de estoque o valor "A separar".
- **Só compre mercadoria com o dinheiro dessa conta.** Se ela não tiver saldo, você está vendendo abaixo do custo ou gastando o dinheiro da reposição.
- A tabela "Conta de estoque" mostra o saldo semana a semana.
- **Por que 51%, e não 42%:**
  - A peça custa 42,4% do preço de **etiqueta**.
  - Com 8% de desconto médio, ela passa a custar 46,1% do que entra.
  - Somando frete (4%) e ICMS de entrada (cerca de 7% na média do estoque), chega a 51%.
  - Se o contador confirmar que não há ICMS de entrada, o percentual cai para 48% sozinho na planilha.

### 8.5 Regra de retirada do dono (calculadora na mesma aba)
Você só pode retirar quando valerem as quatro condições:
1. a loja tiver **3 meses completos aberta** (a primeira retirada possível é em junho de 2027);
2. o **mês anterior tiver dado lucro** no DRE real;
3. a retirada for de **no máximo 50% desse lucro**;
4. a conta movimento continuar com **pelo menos (contas a pagar em 30 dias + colchão de R$ 10 mil)** depois da retirada.

**Nunca tire dinheiro da conta de estoque nem antecipe recebíveis para fazer retirada.** A retirada é feita por transferência registrada (pró-labore ou distribuição de lucro, conforme o contador), e nunca pegando dinheiro da gaveta.

---

## 9. Indicadores (aba **Indicadores**)

| Indicador | Fórmula | Meta | Alerta | Projetado (realista, jun/27) |
|---|---|---|---|---:|
| Margem bruta | (faturamento − custo das peças com frete e ICMS) ÷ faturamento | ≥ 49% | < 46% | 48,8% |
| CMV | custo das peças vendidas ÷ faturamento | ≤ 51% | > 54% | 51,2% |
| Markup praticado | faturamento ÷ custo das peças | ≥ 2,1 (etiqueta 2,36) | < 2,0 | 2,17 |
| Giro do estoque | custo vendido no ano ÷ estoque médio a custo | ≥ 5 vezes/ano | < 3,5 | 6,2 |
| Dias de estoque | estoque a custo ÷ custo vendido por dia | ≤ 75 dias | > 100 dias | 58 |
| Ticket médio | faturamento ÷ nº de vendas | ≥ R$ 153 | < R$ 138 | R$ 153 |
| Peças por venda | peças ÷ vendas | ≥ 1,8 | < 1,5 | 1,8 |
| Vendas por m² | faturamento do mês ÷ 129 m² | ≥ R$ 174/m² (equilíbrio) | abaixo disso | R$ 216 |
| Ponto de equilíbrio | custo fixo ÷ margem de contribuição | vender acima todo mês | mês abaixo | R$ 22.464 |
| Equilíbrio em vendas/dia | equilíbrio por dia ÷ ticket | acima | 2 semanas abaixo | 5,8 |
| Saldo mínimo de caixa | menor saldo do fluxo semanal | ≥ R$ 10 mil | < R$ 10 mil; < 0 = falta caixa | R$ 19,3 mil (até 06/06) |
| Margem líquida | resultado ÷ faturamento | ≥ 8% | < 0 por 2 meses | 7,3% |

Uma vez por mês, lance o seu número real na coluna azul, ao lado do projetado.

---

## 10. Plano de contingência: e se, em 31/03, as vendas estiverem no pessimista?

**Como medir em 31/03** (faturamento de março, na aba Semanal):

| Faixa | Faturamento de março | O que significa |
|---|---|---|
| Verde | ≥ R$ 19,5 mil | cerca de 4,9 vendas/dia ou mais: meta realista |
| Amarela | entre R$ 13 mil e R$ 19,5 mil | abaixo do realista |
| **Vermelha** | **< R$ 13 mil** | cerca de 3,3 vendas/dia ou menos: **cenário pessimista** |

**Se estiver no vermelho**, faça isto em abril, nesta ordem:

1. **Equipe** (é o que mais pesa).
   - **[PREMISSA]** As duas contratações devem ser feitas com **contrato de experiência** (até 90 dias, CLT art. 445). Confirme com o contador e com o Agente 7.
   - O contrato da gerente vence por volta de **01/05**. Ao fim dele, você decide sem multa de 40% nem aviso prévio: troque a gerente por uma 2ª vendedora (equilíbrio de 5,2 vendas/dia) ou fique só com uma vendedora e você no comando (3,6 vendas/dia).
   - **Economia: de R$ 900 a R$ 3.200 por mês.**
2. **Estoque e reposição.**
   - Por 4 a 6 semanas, reponha só **70% do que vendeu**, e só a curva A (os modelos e tamanhos que mais saem).
   - Faça uma **ação de giro** com 20% a 30% de desconto nas peças paradas há mais de 45 dias, aproveitando o Dia da Mulher, a Páscoa e o "esquenta Dia das Mães". Peça parada vira dinheiro.
   - **Não compre coleção nova** além do que já foi pedido para o Dia das Mães.
3. **Despesas.**
   - Marketing pago: de R$ 700 para R$ 300, concentrado em WhatsApp e Instagram orgânico (Agente 6).
   - Revisar o plano da maquininha e as tarifas.
   - Ar-condicionado desligado fora do horário.
   - **Economia: cerca de R$ 600 por mês.**
4. **Prazo com fornecedores.** Com 2 a 3 meses de CNPJ e compras pagas em dia, peça **boleto 30/60 dias** às marcas (Lunender, Rovitex e Rudély costumam trabalhar com prazo para cliente com histórico — ESTIMATIVA, confirmar com o Agente 4). Isso solta de R$ 5 mil a R$ 10 mil de caixa sem juros.
5. **Antecipação.** Só para cobrir uma semana em que o fluxo fique abaixo do colchão. Nunca como hábito.
6. **Novo dinheiro seu (os R$ 30 mil que ficam fora da empresa).** Coloque **só se as três condições valerem**:
   - os passos 1 a 4 já foram feitos;
   - as vendas semanais subiram 3 semanas seguidas, ou seja, o problema é tempo, e não falta de cliente;
   - o dinheiro é para atravessar até o Dia das Mães.

   Comece com no **máximo R$ 15 mil**. **Não coloque dinheiro novo para cobrir prejuízo que se repete todo mês sem ter feito os cortes.**
7. **Linha de parada em 30/06.** Se, depois dos cortes, junho ainda ficar abaixo do novo equilíbrio, o modelo precisa mudar: loja menor, outro mix ou outra equipe. Essa decisão é sua e se toma com os números da planilha.

**Se estiver no amarelo:** faça os passos 2 e 3 e reavalie em 30/04.

---

## 11. Sensibilidade (testado na planilha, mudando só a célula amarela)

| Mudança | Equilíbrio (vendas/dia) | Lucro em 12 meses, realista | Menor saldo até 06/06, pessimista |
|---|---:|---:|---:|
| Base desta rodada | 5,8 | R$ 22,2 mil | R$ 14,8 mil |
| Sem ICMS de entrada (se o contador confirmar) | 5,3 | R$ 33,0 mil | R$ 18,0 mil |
| Desconto médio de 5% em vez de 8% | 5,4 | R$ 31,5 mil | R$ 15,7 mil |
| Sem ICMS de entrada **e** desconto de 5% | 5,0 | R$ 42,4 mil | R$ 18,9 mil |
| 2ª vendedora (R$ 1.800) no lugar da gerente | 5,2 | R$ 33,0 mil | R$ 17,8 mil |
| Sem gerente (dono + 1 vendedora) | 3,6 | R$ 60,9 mil | R$ 25,4 mil |
| Antecipar todo o parcelado | 6,15 | R$ 15,0 mil | R$ 25,4 mil |

**Conclusão:** quem define se a loja dá dinheiro é a equipe, o desconto e o ICMS. Eles pesam mais que a quantidade de estoque.

---

## 12. Como mexer na planilha sem quebrar nada

- **Mude só o amarelo** (Premissas, Custos fixos, valores do Investimento, semanas do Desembolso, tabela de maquininhas) **e o azul** (lançamentos). O resto é fórmula.
- **Valor real de um fornecedor:** digite em Investimento > Detalhe (coluna C). As semanas de pagamento ficam em Desembolso > colunas D a F.
- **Salário ou data de contratação diferente:** aba Custos fixos, colunas B e C.
- **Outro cenário:** mude as vendas por dia em Premissas (linhas "Cenário…").
- **Antecipação:** coloque 1 em "Antecipar o parcelado?" para ver o efeito e 0 para voltar.
- **Feriado municipal:** inclua nas linhas livres da tabela de feriados.
- **A conferência "soma das formas de pagamento" precisa dar 100%.** Na aba Desembolso, a linha "Conferência" precisa mostrar "OK".

---

## Fontes pesquisadas (consultadas em 10/12/2026)
- Salário mínimo previsto para 2027: R$ 1.741 (PLOA 2027) — [Congresso em Foco](https://www.congressoemfoco.com.br/noticia/121825/projeto-de-orcamento-de-2027-preve-salario-minimo-de-r-1741), [CUT/Agência Brasil](https://www.cut.org.br/noticias/salario-minimo-devera-subir-para-r-1-741-em-2027-144f/amp). O valor final sai por decreto no fim de dezembro.
- Alíquota interna geral do ICMS no CE: 20% desde 01/01/2024 (Lei 18.305/2023) — [Simtax](https://simtax.com.br/tabela-de-icms-ceara-2026-aliquotas-e-regras/), [Lei 18.305/2023](https://www.normasbrasil.com.br/norma/lei-18305-2023-ce_442430.html). **O regime de antecipação para o Simples no CE não foi confirmado: pendência do Agente 1 e do contador.**
- Taxas de maquininhas (jun/2026) — [Calculadora Brasil](https://calculadorabrasil.com.br/?p=10733).
- Simples Nacional, Anexo I (faixas e deduções): LC 123/2006, com a redação da LC 155/2016.

---

## RESUMO PARA O ORQUESTRADOR
(cópia em `entregas/resumos/05-financeiro.md`)
## RESUMO PARA O ORQUESTRADOR — Agente 5 · Financeiro · 1ª rodada (10/12/2026)

1. INVESTIMENTO TOTAL R$ 121.115: R$ 1.115 acima do mínimo do dono (R$ 120 mil) e R$ 28.885 abaixo do teto (R$ 150 mil). Composição: estoque R$ 27.788 (peças R$ 25 mil + frete + ICMS de entrada) · estrutura R$ 19.771 · equipamentos R$ 17.178 · adequação R$ 12.500 · legalização R$ 2.500 · pré-operacional R$ 6.900 · folha e contas de jan–fev R$ 6.007 · reserva R$ 5.885 · capital de giro R$ 22.587 (3 meses de custo fixo). Referência de nov/2026: R$ 117.178.
2. TETOS POR AGENTE: Agente 2 R$ 42.071 (estrutura + adequação + ar-condicionado + som) · Agente 4 R$ 26.800 (peças + frete + viagens) · Agente 1 R$ 2.500 (e confirmar o ICMS de entrada, R$ 1.788 reservados) · Agente 6 R$ 4.700 antes de abrir + R$ 700/mês · Agente 7 R$ 8.778 (PDV, maquininha, câmeras, uniformes, exames); folha: gerente R$ 2.500 e vendedora R$ 1.800 (ESTIMATIVA).
3. DESEMBOLSO: aporte de R$ 120 mil na semana 1 (04/01). O pico de gastos é de 01 a 21/02 (semanas 5 a 7: R$ 63 mil, com compra de estoque nas semanas 5 e 7 e saldo do mobiliário na semana 6). O CNPJ e a conta PJ precisam estar abertos antes de 01/02 [DEPENDE DE: Agente 1].
4. SALDO MÍNIMO NOS 90 DIAS: R$ 28.169 (pessimista), R$ 28.771 (realista), R$ 29.568 (otimista), todos na semana 12 (22–28/03). Até 06/06: R$ 14,8 mil, R$ 19,3 mil e R$ 24,9 mil. O caixa não fica negativo em nenhum cenário até 06/06. No pessimista, se nada for feito, ele fica abaixo do colchão de R$ 10 mil por volta de jul–ago/2027 (estimativa).
5. PONTO DE EQUILÍBRIO REFEITO: R$ 22.464/mês (antes R$ 12.373) = R$ 887/dia = R$ 5.320/semana = 5,8 vendas/dia = 10,4 peças/dia. Os motivos são a gerente CLT, o desconto de 8% e o frete + ICMS de entrada. A margem de contribuição é de 37,5%.
6. METAS DIÁRIAS DO CENÁRIO REALISTA: março 4,9 vendas e 8,8 peças/dia (R$ 750/dia, R$ 19,5 mil no mês, abaixo do equilíbrio por causa da rampa); abril 6,0 vendas/dia (R$ 22,8 mil); maio 8,8 vendas/dia (R$ 33,5 mil, Dia das Mães); mês normal 7 vendas e 12,6 peças/dia (R$ 1.071/dia). Ticket médio de R$ 153 depois do desconto.
7. DRE EM 12 MESES (mar/27–fev/28): pessimista −R$ 28,1 mil · realista +R$ 22,2 mil (6,8%; antes R$ 57,5 mil) · otimista +R$ 85,9 mil. Payback no realista: cerca de 5 anos.
8. A DECISÃO QUE MAIS PESA É A EQUIPE: sem gerente, o equilíbrio cai para 3,6 vendas/dia; com uma 2ª vendedora no lugar da gerente, para 5,2. Recomendo contratar as duas com contrato de experiência [DEPENDE DE: Agente 7 e contador].
9. REGRAS: separar 51% de cada venda numa conta PJ só de estoque (e não 42%, por causa do desconto, do frete e do ICMS); não antecipar recebíveis por rotina (antecipar tudo custa R$ 7,2 mil/ano); nenhuma retirada antes de 3 meses abertos, e depois no máximo 50% do lucro do mês anterior.
10. CONTINGÊNCIA EM 31/03: se março faturar menos de R$ 13 mil → mexer na equipe ao fim da experiência (cerca de 01/05), repor 70% só da curva A, liquidar peças paradas, pedir boleto 30/60 dias, cortar o marketing para R$ 300. Aporte novo de no máximo R$ 15 mil e só com as vendas crescendo. Linha de parada em 30/06.
11. PENDÊNCIAS: ICMS de entrada de 13% sobre as compras de fora do CE é premissa prudente [DEPENDE DE: Agente 1]; custo e preço médio, frete e prazo dos fornecedores [DEPENDE DE: Agente 4]; valores reais do mobiliário e as datas de pagamento [DEPENDE DE: Agente 2]; inauguração [DEPENDE DE: Agente 6]; salários, maquininha e sistema [DEPENDE DE: Agente 7].
12. Arquivos: entregas/05-financeiro/plano-financeiro-rodada-1.xlsx (14 abas, com fórmulas, recalculado no LibreOffice, sem erros) · plano-financeiro-rodada-1.md · gera_plano_financeiro.py (refaz a planilha para o fechamento).

### PERGUNTAS PARA O DONO
1. A gerente CLT precisa estar desde o início, já que o senhor estará na loja o tempo todo? Qual salário? (Premissa: R$ 2.500, contratada em 01/02.)
2. O saldo final da obra civil sai destes R$ 120–150 mil? Quanto e quando? (Premissa: não sai.)
3. Confirma depositar R$ 120 mil na conta PJ e deixar os outros R$ 30 mil fora da empresa, como reserva para contingência?
4. Quais são os feriados municipais de Canindé, e a loja abre em feriados ou domingos de festa?
5. O senhor já tem relacionamento com algum banco ou maquininha (BNB, BB, Caixa, cooperativa)?
6. Já existe ar-condicionado no imóvel? (Premissa: não; R$ 9 mil no orçamento.)
7. Pró-labore: o contador exige um pró-labore mínimo? (Premissa: R$ 0.)
