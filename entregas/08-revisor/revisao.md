# Revisão independente: Agente 8 (investidor e auditor)

> **Data:** 11/12/2026. **Revisor:** Agente 8. Não participei do planejamento.
> **Base lida:** `contexto/contexto-comum.md`, `contexto/respostas-do-dono.md` (inclusive as decisões 11 a 17), os resumos em `entregas/resumos/` (01, 02, 04, 05, 06, 07), o plano financeiro FINAL (`entregas/05-financeiro/plano-financeiro-final.md` e `gera_plano_financeiro.py`) e as entregas completas citadas em cada item.
> **Não existe** `entregas/00-orquestrador/cronograma-mestre.md`. Revisei o caminho crítico juntando os cronogramas de cada agente. Isso, por si só, já é um problema (ver P1).
> **Rótulos:** os números são dos agentes (com arquivo e linha citados) ou são CÁLCULO meu a partir deles. Quando a conta é minha, ela vem como ESTIMATIVA do revisor.

---

## Veredito: **EXECUTAR COM AJUSTES**

**Motivo:** a conta fecha. O investimento recomendado de R$ 142.239 soma certo, grupo por grupo. Com R$ 150 mil e os cortes, o caixa cobre o sinal da marcenaria (semana 2), o estoque (semana 4) e o saldo da marcenaria (semana 5) sem ficar negativo. O estoque cabe no espaço, e o layout usa bem os 23 m.

O plano tem, porém, **três fragilidades que podem custar a data de 27/02 ou o capital**:
1. um fevereiro sem folga e sem cronograma único;
2. um orçamento cuja folga real é bem menor que os R$ 7.761 anunciados;
3. uma premissa de ticket (R$ 160,71) que, se falhar, derruba o lucro do cenário realista de R$ 34 mil para perto de zero.

Nada disso exige refazer o plano. Exige **5 condições antes do primeiro pagamento grande**, o sinal da marcenaria em 12/01:
- (a) a marcenaria com escopo item a item e data de entrega por escrito;
- (b) a confirmação de que os R$ 150 mil existem nas duas datas;
- (c) a resposta do contador sobre o ICMS e sobre a dispensa de alvará em Canindé;
- (d) a Viagem 1 feita com a gerente;
- (e) um cronograma-mestre único.

---

## O que está bom (uma linha cada)

- **Soma do investimento:** os 9 grupos somam exatamente R$ 142.239 (`plano-financeiro-final.md`, seção 2.1), e "estrutura" e "adequação" batem item a item com a lista do Agente 2.
- **Estoque × espaço:** o Agente 2 comporta ~510 roupas expostas e ~460 no estoque com as 3 estantes iniciais (~720 com 5) (`projeto-layout.md`, seção 8; `lista-mobiliario.md`, E15). O Agente 4 quer ~450 expostas e ~200 guardadas (`resumos/04-compras.md`, item 13). **Cabe.**
- **Fundo de 23 m:** não há metade morta. Plus size, modesta e alfaiataria (categorias de destino) ficam em y 12,5–17,5, provadores e promoção no fundo e a parede focal no eixo da porta (`projeto-layout.md`, seções 2 e 3).
- **Circulação e acessibilidade:** corredores de ~2,00 m, P4 com 1,80 × 1,80 m e giro de Ø1,50, caixa com trecho de 0,80 m. Está no mínimo usual; o Agente 1 ainda deve conferir o item da NBR 9050.
- **Jornada:** o conflito de 46 h × 44 h foi resolvido sem hora extra (`07-operacao/escala.md`, seção 2).
- **Operação:** NFC-e com contingência off-line, Pix só com crédito confirmado e câmera nunca dentro do provador (`07-operacao/equipamentos-ti.md`).
- **Contingência:** existe plano de contingência com gatilho e linha de parada (`plano-financeiro-final.md`, seção 10). Raro em plano de primeira loja.

---

## Os 10 problemas mais graves

### ALTO IMPACTO

#### P1. Fevereiro não tem folga, e não existe um cronograma único que reflita as decisões 13, 14 e 17 do dono

**O que está errado:**
- O cronograma de instalação do Agente 2 (`02-design/cronograma-instalacao.md`) ainda é a **versão 1, com seminovos**. Ele traz a "viagem a Fortaleza de 11 a 13/02 para manequins e araras seminovas" (linha 34) e a "obra do vão da vitrine de 18 a 29/01" (linha 21).
  - A v2 (`lista-mobiliario.md`, seção 7) trocou isso por compras on-line de 05 a 08/01.
  - Depois, o dono trocou quase tudo pela marcenaria de R$ 20 mil (resposta 14).
  - O Agente 5 cortou a vitrine (plano B).
  - **Nenhum arquivo junta essas quatro versões.**
- A sequência real é apertada:
  - marcenaria fechada até **12/01** e entregue de **02 a 05/02**: **~3 semanas de produção** para canaletado, balcão, mesas, nichos, tablado, estantes e araras, numa marcenaria de interior que volta devagar das férias (o próprio Agente 2 avisa, no cabeçalho do cronograma);
  - **Carnaval de 06 a 10/02** sem mão de obra;
  - fachada e provadores de 11 a 18/02;
  - **vistoria em 19/02**;
  - certificado dos Bombeiros até **19/02**;
  - alvará até **26/02**, véspera da inauguração (`01-legalizacao/checklist-abertura.md`, linhas 81 e 82).
- **Tarefas com chance alta de atrasar:**
  - (1) a marcenaria;
  - (2) a viabilidade e a IE em plena virada do ano (prefeitura em recesso);
  - (3) a chegada das marcas do Sul até 19/02;
  - (4) o alvará;
  - (5) a arte da fachada, que precisa estar aprovada no **mesmo dia** em que o logo fica pronto (15/01, `resumos/06-marketing.md`, item 14, × `resumos/02-design.md`, item 7).
- **Chance média:** a contratação da gerente e as compras on-line pequenas (iluminação) chegando até 29/01.
- **Chance baixa:** a Enel. O padrão já é trifásico. Só pesa se o instalador dos splits pedir aumento de carga.

**Evidência:**
- Agente 2: `cronograma-instalacao.md`, linhas 18, 21, 28, 31, 34 e 37; `lista-mobiliario.md`, seção 7.
- Agente 1: `checklist-abertura.md`, linhas 81, 82 e 122.
- Agente 5: seção 2.2 (pagamento de 50% em 12/01 e 50% em 02–05/02 é [PREMISSA]).

**Consequência:**
- Se a marcenaria atrasar **1 semana**, a montagem cai no Carnaval e empurra a fachada e os provadores para 15–22/02. A folga de 20 a 26/02 desaparece, e a arrumação da mercadoria (24–26/02) vira madrugada.
- Se atrasar **2 semanas**, a inauguração de 27/02 cai.
- **Custo por semana de adiamento (ESTIMATIVA do revisor):**
  - ≈ R$ 2.000 de custo fixo sem venda (R$ 8.697/mês ÷ 4,3);
  - ≈ R$ 1.900 de margem perdida (R$ 4.725/semana realista × 40,5%);
  - **total ≈ R$ 3.900 por semana;**
  - mais a perda de parte dos R$ 3.000 da inauguração (convites de 15 a 19/02 e carro de som de 25 a 27/02 já contratados).

**Correção recomendada:**
1. **Orquestrador:** montar o cronograma-mestre único antes de 04/01, com a marcenaria no lugar das compras on-line e a vitrine no plano decidido.
2. **Dono:** pedir o orçamento da marcenaria **ainda em dezembro** e assinar até **07/01**, com as medidas tiradas em 04/01. O contrato deve ter:
   - lista item a item;
   - **data de entrega em 29/01** (deixa uma semana de folga antes do Carnaval);
   - entrega por etapas: 1º balcão, estantes e canaletado das zonas Z2–Z3; depois o resto;
   - saldo pago só na entrega montada.
3. Tudo o que for metal (araras, giratória, cremalheiras, barras, estantes) deve ser comprado on-line de **05 a 08/01**, como na v2 do Agente 2, e **não** ficar com a marcenaria (ver P2).
4. **Bombeiros:** instalar extintores e luminárias de emergência até **29/01** (não dependem dos móveis) e protocolar em **01/02**, e não em 05/02.

---

#### P2. A folga do orçamento é menor do que parece: há R$ 6 mil a R$ 14 mil de itens fora da conta

**O que está errado:**
- Os R$ 20 mil da marcenaria são uma **[PREMISSA] de escopo** do Agente 5 (`plano-financeiro-final.md`, seção 2.2).
- Ele colocou "dentro" itens que **um negócio de venda de madeira normalmente não fabrica**: cremalheiras de aço (E2, R$ 955), barras e braços cromados (E3, R$ 1.968), araras de chão de aço (E4, R$ 640), arara giratória (E5, R$ 630) e estantes de aço (E15, R$ 1.914). São **R$ 6.107** (`02-design/lista-mobiliario.md`, linhas 42 a 55).
- Também ficaram fora de qualquer orçamento:
  - a **grade de enrolar da fachada**, de R$ 2.500 a 4.000, "se ainda não houver" (`lista-mobiliario.md`, linha 312);
  - o eventual **laudo elétrico com ART** dos Bombeiros (`checklist-abertura.md`, linha 81);
  - o **3º split**, que o Agente 2 dá como provável se a porta ficar aberta, o costume do Centro (`projeto-layout.md`, seção 12);
  - o **seguro**, que só começa em 01/03 (`gera_plano_financeiro.py`, linha 312), embora R$ 22 mil de mercadoria cheguem em 28/01 e R$ 20 mil de móveis em 02–05/02.

**Evidência:**
- Folga declarada: R$ 7.761 abaixo do teto, mais R$ 7.711 de reserva (`plano-financeiro-final.md`, seções 1 e 2.1).

**Consequência:**
- Se a marcenaria excluir o metal, entram **+R$ 6.107**.
- Com a grade de enrolar, entram mais R$ 2.500 a 4.000.
- Se o dono quiser a vitrine de volta (P6), entram mais R$ 4.450.
- **Total: de R$ 6,1 mil a R$ 14,6 mil.** No pior caso, a conta come a folga inteira e quase toda a reserva de imprevistos **antes de abrir a loja**, com o dono já sem dinheiro novo ("sem dinheiro novo além dos R$ 150 mil", `resumos/05-financeiro.md`, item 10).

**Correção recomendada:**
1. Orçamento da marcenaria **item a item, por escrito**.
2. O Agente 5 roda de novo a aba Investimento com o escopo real, a grade (se faltar) e o **seguro a partir de 25/01**.
3. **Regra:** a reserva de imprevistos (R$ 7.711) não pode ser usada antes de 27/02 para nada que não seja exigência legal.

---

#### P3. A premissa de ticket de R$ 160,71 é a mais frágil do plano e decide se a loja dá lucro

**O que está errado:**
- O ticket vem de **1,8 peça × R$ 97,05 − 8%** (`plano-financeiro-final.md`, seção 6). As duas partes são ESTIMATIVA:
  - o preço médio de R$ 97,05 depende de **todos** os preços de atacado do Agente 4, que são ESTIMATIVA (`resumos/04-compras.md`, item 1);
  - 1,8 peça por venda é premissa do contexto, nunca medida em Canindé.
- **25% das peças** ficam na faixa de R$ 129,90 a 149,90 (`resumos/04-compras.md`, item 5). O próprio contexto diz que a cliente de classe C "aceita peças de R$ 40 a R$ 140" (`contexto-comum.md`, linha 32), e o PIB per capita é de ≈ R$ 11,8 mil.
- O Agente 6 avisa que "Boutique" pode soar cara (`resumos/06-marketing.md`, item 1).
- **7 vendas por dia é plausível como loja madura** (≈ 2.100 vendas por ano numa cidade de 77 mil habitantes). O plano reconhece que **não** é o número de março: o realista de março é 4,9 por dia, **abaixo do equilíbrio de 5,3**.

**Evidência e conta (CÁLCULO do revisor sobre a planilha do Agente 5):**
- O equilíbrio em R$ não muda com o ticket: são R$ 854 por dia. O que muda é quantas vendas são precisas para chegar lá:

  | Ticket | Vendas por dia no equilíbrio | Lucro do realista (7 vendas/dia) |
  |---:|---:|---|
  | R$ 160,71 (plano) | 5,3 | ≈ R$ 34 mil/ano |
  | R$ 145 (alerta do Agente 5) | 5,9 | cai à metade |
  | **R$ 130** (1,5 peça × R$ 94 − 8%) | **6,6** | **≈ R$ 580/mês, menos de R$ 10 mil/ano** |

- O pessimista já dá **−R$ 25.514** em 12 meses, com 100% do dinheiro disponível do dono investido.
- **Horário:** a loja fecha às **17h** de segunda a sexta e às **14h** no sábado (resposta 8). A servidora e a professora (8% do público) e quem trabalha no Centro até as 17h só conseguem comprar no sábado de manhã. O próprio Agente 7 escreve: "Quem trabalha até as 17h no Centro compra depois do expediente" (`escala.md`, seção 7).

**Consequência:** com o ticket a R$ 130, o cenário "realista" vira, na prática, o de equilíbrio. O caixa de junho no pessimista é de R$ 13.829 (`plano-financeiro-final.md`, seção 4), e a linha de parada fica em 30/06.

**Correção recomendada:**
1. **Antecipar o gatilho de contingência de 31/03 para sáb 20/03.** Em 31/03, a 1ª entrega do O/I (~15/03) e duas reposições já foram pagas.
2. **Medir a 1ª semana (ver a lista abaixo) e decidir por faixas:**
   - semanas fora da inauguração e do Dia da Mulher (01–06/03 e 15–20/03) com **≥ R$ 4.700**: está no realista;
   - com **≤ R$ 2.700**: está no pessimista (CÁLCULO: R$ 10,8 mil do pessimista de março ÷ 24 dias × 6).
3. Agente 4: **limitar a faixa premium a 15% das peças** na abertura e subir a faixa de entrada (até R$ 69,90) de 22% para ~30%. O ticket cai um pouco, mas a conversão de quem entra "só para olhar" sobe.
4. **Testar horário até as 18h** de segunda a sexta a partir de 15/03, se o relatório por horário mostrar movimento depois das 16h. Isso exige refazer a escala do Agente 7.

**O que o dono deve medir na 1ª semana (todo dia, no relatório das 17h15):**
1. **Entradas na loja por hora** (contador manual de clique na mão da vendedora, ~R$ 20). Sem isso não dá para saber se o problema é movimento ou conversão.
2. **Conversão** = vendas ÷ entradas. Esta é a primeira base da loja; compare semana a semana.
3. **Vendas por dia** contra 4,9 (realista de março) e 2,8 (pessimista com a rampa).
4. **Ticket** contra R$ 160 (alerta abaixo de R$ 145) e **peças por venda** contra 1,8 (alerta abaixo de 1,5).
5. **% das vendas por faixa de preço** (entrada, médio, premium) contra o mix comprado (22%, 53%, 25%).
6. **Tamanhos vendidos** (P, M, G, GG e G1–G4) contra a grade comprada (P1 M2 G2 GG1).
7. **Provas × compras** (quantas clientes provaram e quantas levaram) e **objeção de preço** anotada ("achou caro").
8. **"Como conheceu?"** (8 códigos do Agente 6) e **"pedidos que não tínhamos"** (já no relatório do Agente 7).
9. **% parcelado e número médio de parcelas** contra 35% e 4x, porque mudam o caixa.
10. **Vendas depois das 16h** (% do dia), que decide o teste de horário.

---

#### P4. A Viagem 1 (28/01), que compra o "esqueleto" da loja, será feita por quem não tem experiência, e a mercadoria chega antes dos móveis

**O que está errado:**
- O Agente 4 desenhou a Viagem 1 com a gerente: R$ 8.520 em **237 peças** de 4 fábricas, **35% do estoque inicial**, com avaliação das fábricas pela ficha (`04-compras/calendario-compras.md`, linha 14; `resumos/04-compras.md`, item 14).
- O dono decidiu ir **sozinho** e contratar a gerente só em 01/02 (resposta 17). O dono "não tem experiência em varejo de moda" (`contexto-comum.md`, linha 10).
- As 237 peças chegam em **28/01**:
  - durante a pintura (26–30/01, `cronograma-instalacao.md`, linha 24);
  - **antes** das estantes do estoque (02–05/02, dentro da marcenaria);
  - sem seguro (P2).
- O Agente 7 ainda trabalha com a gerente em 25/01, e as datas de experiência dele (10/03 e 24/04) não batem com as do Agente 5 (17/03 e 01/05).

**Consequência:**
- Escolher modelo, cor e grade errados em 35% do estoque deixa peças sem giro.
- **Cada 10% de erro custa ≈ R$ 850 parados** (ESTIMATIVA do revisor) e só pode ir para liquidação depois de 28/04 (regra dos 60 dias, `resumos/04-compras.md`, item 11).
- Mercadoria na obra corre risco de sujeira de tinta e pó.

**Correção recomendada (custo zero):**
- **Passar a Viagem 1 para qui 04/02**, com a gerente, que já terá começado em 01/02 (evite 03/02, Dia do Romeiro, com a cidade cheia).
- A mercadoria chega com as estantes montadas.
- O desembolso de R$ 8.520 anda 1 semana, e o caixa comporta: a semana 5 já recebe o aporte de R$ 30 mil.
- **Alternativa:** manter 28/01 e antecipar a gerente para 25/01 (+R$ 750, Agente 7).
- **Em qualquer caso:** usar o cômodo da frente de 3 × 3 m, que é fechado, como **depósito trancado provisório** até 05/02.

---

### MÉDIO IMPACTO

#### P5. 55% do estoque inicial depende de uma cadeia longa: CNPJ e IE até 22/01, cadastro de cliente novo, pagamento antecipado, frete do Sul atravessando o Carnaval e ICMS ainda sem confirmação

**O que está errado:**
- As marcas somam **R$ 13.416 (306 peças)**, pagas em 25–29/01, com chegada **limite em 19/02** (`calendario-compras.md`, linhas 13 e 19).
- Custo extra sobre a mesma compra feita em Fortaleza: **ICMS de 16,25% + frete de ~5%** contra **3%** (`plano-financeiro-final.md`, seção 2.1: ICMS de R$ 2.180 e frete de R$ 661).
- **Inconsistência:** o Agente 4 formou os preços com ICMS de **10%** (`04-compras/precificacao.md`, linha 18), e o Agente 5 usa **16,25%**. O markup final cai para **2,28×**, abaixo do alvo de 2,3×, e **nenhum preço foi refeito**.
- **Se as marcas não chegarem**, a loja abre só com as **342 peças de Fortaleza**. Isso fica abaixo do mínimo de **~350 peças expostas** que o Agente 2 define como "a loja parece vazia" (`projeto-layout.md`, seção 8).

**Consequência:**
- ≈ **R$ 2.600 a mais de custo** no estoque inicial por comprar no Sul em vez de Fortaleza (CÁLCULO: R$ 13.416 × [16,25% + 6% − 3%]).
- Risco de abrir com a loja meio vazia, ou de fazer uma viagem extra de emergência a Fortaleza em 22–24/02.

**Correção recomendada:**
- **Inverter o peso no estoque inicial: ~70% Fortaleza e ~30% marcas.** Ficam só Lenis (jeans) e Rovitex (plus, frete grátis); Rudély e Bella Herança passam para a 1ª reposição, já com dados.
  - É o plano B do próprio Agente 4 (`resumos/04-compras.md`, item 12) virando plano A.
- **Nenhum pagamento às marcas antes de:** (a) IE ativa; (b) % do ICMS confirmado pelo contador; (c) prazo de entrega por escrito com data anterior a 15/02.
- Agente 4: refazer o preço das peças do Sul com o ICMS confirmado.

---

#### P6. O corte da vitrine (plano B) economiza R$ 4.450, mas tira o principal "anúncio grátis" da loja e quebra os planos de outros 3 agentes

**O que está errado:**
- O Agente 2 deu à vitrine a nota mais alta (20, contra 16 do estoque) porque ela "dobra a frente que vende, de 2,40 m para 5,40 m" (`projeto-layout.md`, seção 1).
- O Agente 5 cortou a vitrine (seção 2.3). Com isso, ficaram sem base:
  - a "cobertura de 3 m da vitrine até 03/02" e o QR na vitrine do Dia do Romeiro (Agente 6, `resumos/06-marketing.md`, itens 4 e 12);
  - a vitrine V1 acesa em 26/02, à noite (Agente 2, `cronograma-instalacao.md`, linha 40);
  - a troca de vitrine quinzenal (Agente 7, `escala.md`, seção 4).
- No plano B, a zona Z1 (0–3 m), a única visível da rua pela porta, fica **"sem produto"**.
- Para comparar: o mesmo orçamento soma **R$ 5.000 de uma profissional do feed** por ~9 semanas (resposta 15).

**Consequência (ESTIMATIVA do revisor):**
- Se a vitrine trouxer **+0,5 venda por dia**, isso dá ≈ R$ 814 por mês de margem (0,5 × R$ 160,71 × 25 dias × 40,5%). **Ela se paga em ~5,5 meses e continua vendendo por anos.**
- O contrato do feed termina em 06/03.

**Correção recomendada:**
1. Responder as perguntas 3 e 4 do Agente 2 **antes de 04/01**: a fachada do cômodo já tem porta de enrolar ou janela? A porta de entrada é de vidro? Se já houver vão, o custo cai muito.
2. Se o engenheiro liberar por até ~R$ 5.250, **fazer a vitrine** e cobrir o valor renegociando o escopo da profissional do feed (por exemplo, 3 meses pelo mesmo valor, ou R$ 3.000 por 2 meses). Decisão do dono.
3. **Se ficar o plano B:** pôr 2 manequins e a mesa de novidades **dentro da faixa visível da porta** (y 0,5–2,5), contrariando a "descompressão", e avisar os Agentes 6 e 7 para trocarem "vitrine" por "entrada".

---

#### P7. O plano depende do dono em ~26 horas fixas por semana no salão, e não tem substituto

**O que está errado:**
- A escala sem hora extra só funciona com o dono no salão:
  - de segunda a sexta, das 11h às 13h e das 16h45 às 17h15;
  - terça, das 8h às 11h;
  - quarta, das 14h às 17h15;
  - sábado, das 8h às 14h15 (`07-operacao/escala.md`, seção 3).
- Ao mesmo tempo, ele faz **todas** as viagens a Fortaleza (18/02, 03–04/03, 17–18/03 e 31/03–01/04, `rotina-do-dono.md`, cabeçalho), o banco, o Instagram e a conciliação.
- Ele é o **único** que cancela nota e autoriza desconto (`rotina-do-dono.md`, seção 4.3).
- A regra "nunca menos de 2 pessoas no salão" (`escala.md`, seção 3) **não fecha** quando ele falta: terça de manhã e quarta à tarde ficam com 1 pessoa.
- O plano supõe que o dono mora em Canindé o tempo todo (resposta 1). **Se ele tiver qualquer outra ocupação** (outro trabalho, aulas, propriedade em outra cidade), a escala cai.

**Consequência:**
- Uma semana de dono doente ou fora obriga a fechar ~13 h por semana, a quebrar a regra de segurança ou a contratar às pressas um reforço intermitente (≈ R$ 550–650 por semana, pela conta do Agente 7, `escala.md`, seção 7).
- Sem o dono, também param a reposição e a aprovação de desconto e de troca.

**Correção recomendada:**
1. Ter uma **3ª pessoa de confiança** (familiar ou intermitente) treinada até 25/02 para cobrir almoços e ausências.
2. Dar à gerente **poder limitado por escrito** (cancelar nota até R$ X, desconto até 10%).
3. Fazer as reposições de março **por WhatsApp e despacho** (o próprio Agente 4 prevê isso na Reposição 1, `calendario-compras.md`, linha 22), e não por viagem.
4. O dono responde, por escrito, quantas horas por semana pode garantir até junho.

---

#### P8. Legal e tributário: o essencial está mapeado, mas as respostas que decidem a data ainda não existem, e há lacunas

**O que está errado:**
- **Alvará:** o habite-se é desconhecido e não se sabe se Canindé aplica a dispensa de baixo risco (CGSIM 51) (`checklist-abertura.md`, riscos R2 e R3). A saída de abrir com "protocolo do pedido" **não substitui o alvará**, como o próprio Agente 1 diz.
- **Bombeiros:**
  - a Portaria 303/2024 não foi lida pelo Agente 1;
  - a regra de "porta totalmente aberta durante o funcionamento" (`checklist-abertura.md`, linha 139) conflita com a premissa do Agente 2 de que os 48.000 BTU só bastam **com a porta fechada** (`projeto-layout.md`, seção 12);
  - a Portaria CBMCE 618/2025 trata de multa, interdição e embargo (normasbrasil.com.br, lida em 11/12/2026) e mostra que o risco de abrir irregular não é teórico.
- **ICMS:** a carga está entre 13% e 16,25% (Agente 1) e o Agente 4 usou 10%. Está pendente de confirmação pelo contador e pela Sefaz-CE. Também falta saber se a loja pode se credenciar para pagar no dia 20.
- **Lacunas que não vi tratadas:**
  - **etiquetagem têxtil (Inmetro)**: a loja responde por vender peça sem etiqueta de composição. Fábricas pequenas de Fortaleza às vezes entregam sem ela. Só aparece como item da ficha de avaliação (`04-compras/ficha-avaliacao-fabrica.md`, linha 63), e não como regra de recebimento. Confirmar a portaria vigente com o contador;
  - **licença do carro de som** (25–27/02) na prefeitura;
  - **nota fiscal em todas as compras de polo** (José Avelino e Centro Fashion vendem muito sem nota; o Agente 1 exige nota, o que pode encarecer a peça e mudar o custo estimado pelo Agente 4).

**Consequência:**
- Abrir sem alvará e sem certificado traz risco de multa ou interdição na semana de inauguração.
- O ICMS errado distorce o preço de 55% do estoque (P5).

**Correção recomendada:**
1. Contador responde por escrito **até 08/01**: ICMS (% e artigo), credenciamento, dispensa de alvará em Canindé, exigência de habite-se, licença de letreiro e de carro de som.
2. Perguntar ao CBMCE se porta de vidro fechada, **sem tranca e com mola**, atende a regra da saída.
3. Incluir no POP de recebimento do Agente 7: **"peça sem etiqueta de composição e tamanho não entra"**.

---

### BAIXO IMPACTO (barato de corrigir, caro de ignorar)

#### P9. Mix: perfis atendidos de forma desigual, linhas das fábricas adivinhadas pelo nome e O/I do Sul para uma cidade quente

**O que está errado:**
- **Linhas das fábricas:** a linha de produto de cada fábrica de Fortaleza é [PREMISSA] tirada do nome ("Girls Chick é jovem", "Kjota é plus", `plano-compras-inicial.md`, linha 82). São 45% do estoque.
- **Mulher 50+ (7%, roupa de missa e conforto):** não tem linha própria. Fica diluída em vestidos e modesta.
- **Romeira:** recebe só 6 a 8 peças brancas da verba de ajuste (linha 141). Aceitável, porque o Dia do Romeiro é antes da abertura.
- **Outono/Inverno:** são R$ 5.000 de coleções de marcas do Sul fechados até 29/01, **sem nenhum dado de venda** (`calendario-compras.md`, linha 15). Coleção de inverno do Sul tende a ter tecido pesado e manga longa. Em Canindé, "inverno" é a quadra chuvosa, que continua quente (o Agente 2 lembra a quadra chuvosa de fevereiro a abril, `projeto-layout.md`, seção 12).
- **Grade:** a grade P1 M2 G2 GG1 pode não existir nas marcas, que muitas vezes vendem grade fechada (o Agente 4 reconhece isso só para Fortaleza, linha 176).
- **Cópia:** as peças de polo de Fortaleza são as mesmas que as sacoleiras e as lojas de Instagram de Canindé compram. A cliente acha "a mesma blusa" mais barata.

**Consequência:**
- O O/I errado deixa até R$ 5.000 parados de março a maio, no mês em que o caixa do pessimista chega ao mínimo.
- Faltar o perfil 50+ deixa de atender ~7% das vendas.

**Correção recomendada:**
1. O/I **só por pronta entrega em março e abril**, escolhido com a curva ABC (é a pergunta 4 do Agente 4: responder "não fechar em janeiro").
2. Separar **~30 peças para a 50+** (vestido midi com manga, blusa solta de viscose, até GG) dentro do estoque inicial.
3. Confirmar a linha de cada fábrica até 15/01, como já previsto.
4. Pedir às fábricas **exclusividade do modelo em Canindé** nos modelos de vitrine e evitar os modelos mais vistos na feira.

---

#### P10. Riscos operacionais esquecidos e documentos desatualizados

**O que está errado:**
- **Cofre e nobreak adiados para abril** pelo corte do Agente 5 (seção 2.3). O controle de caixa do Agente 7 **depende do cofre**: "Todo dinheiro acima de R$ 500 vai para o cofre" (`rotina-do-dono.md`, seção 4.4). A queda de energia é mais provável justamente na quadra chuvosa (fevereiro a abril).
- **Chuva e alagamento:** o estoque fica no fundo, encostado no WC e na hidráulica (`projeto-layout.md`, seção 6). Nenhum agente prevê a 1ª bandeja acima do piso nem caixas fora do chão. Chuva forte também derruba o movimento do Centro.
- **Furto:** o caixa fica a ~15 m da porta (y 14,5–16,5). A zona de novidades (y 3–5,5), perto da saída, fica sem ninguém quando a vendedora acompanha uma cliente ao provador.
- **Rotatividade:** a gerente é a única pessoa com experiência em varejo. Se sair na experiência (17/03), a loja fica sem ninguém que saiba vender moda. Não há 2ª colocada da seleção guardada.
- **Documentos desatualizados que vão confundir o dono:**
  - `rotina-do-dono.md` manda separar **51%** das vendas (o Agente 5 final diz **48%**) e usa as datas de experiência da gerente de 25/01;
  - o Agente 6 paga a profissional do feed em 1.500/1.500/2.000, e o Agente 5 em 2.500/2.500;
  - `calendario-90-dias.md` e `canais-digitais.md` ainda têm "[NOME]".

**Consequência (ESTIMATIVA do revisor):** pequena em R$. Cofre ≈ R$ 350 e nobreak ≈ R$ 400 (`equipamentos-ti.md`, linhas 38 e 39). Um único furto ou alagamento de uma estante custa mais que isso.

**Correção recomendada:**
1. **Devolver o cofre e o nobreak** à compra de fevereiro (+R$ 750) e compensar com o corte de decoração ou do arco de balões.
2. Estantes com a 1ª bandeja a 15 cm do piso, nada no chão do estoque, e checar goteiras antes de 20/02.
3. Ter sempre 1 pessoa fixa na zona da frente e o espelho focal visível do caixa.
4. Guardar a 2ª colocada da seleção da gerente e da vendedora.
5. Rodar de novo os Agentes 6 e 7 só para alinhar números e datas ao plano final.

---

## Respostas diretas aos 8 pontos de verificação

| # | Pergunta | Resposta |
|---|---|---|
| 1 | O orçamento bate com o plano financeiro? O estoque cabe? O caixa cobre as datas? | **Bate e cabe.** O caixa cobre o sinal da marcenaria (12/01), o saldo (02–05/02) e as compras (semanas 4 e 7) **se os R$ 30 mil entrarem até 01/02**. A folga real é menor do que parece (P2). |
| 2 | O caminho crítico é realista? | **Apertado demais em fevereiro.** Chance alta de atraso: marcenaria, IE na virada do ano, marcas do Sul, alvará e arte da fachada (P1, P5, P8). |
| 3 | 7 vendas por dia e ticket de R$ 150 são plausíveis? | 7/dia é plausível como loja madura, não em março (4,9). O ticket de R$ 160 é o número mais frágil (P3). A lista do que medir está no P3. |
| 4 | O layout funciona? | **Bom.** Os 23 m estão bem usados, a circulação e o P4 cumprem o mínimo. A dúvida é o cômodo da frente, que no plano B vira depósito e deixa metade da fachada cega (P6). |
| 5 | O mix e a compra estão certos? | Os 7 perfis estão cobertos, menos a 50+, que está fraca. Os riscos são o O/I do Sul e as linhas das fábricas adivinhadas. Faixa premium alta para a classe C (P3, P9). |
| 6 | Falta licença? O ICMS de entrada entrou no custo? | O ICMS entrou no custo pelo Agente 5 (16,25%), **mas não no preço** do Agente 4 (10%). Faltam a etiquetagem têxtil, o carro de som e a resposta sobre alvará e habite-se (P8). |
| 7 | O plano funciona sem o dono? | **Não.** São ~26 h fixas por semana sem substituto (P7). |
| 8 | Quais riscos foram esquecidos? | Cofre e nobreak cortados, chuva no estoque, seguro só em março, rotatividade da gerente e cópia pelas sacoleiras (P2, P9, P10). Inadimplência é baixa (não há crediário), e o golpe do Pix já está coberto. |

---

## Perguntas que o dono deve responder antes de começar

1. **Dinheiro:** os R$ 150 mil estarão na conta da empresa em 04/01 (R$ 120 mil) e até 01/02 (R$ 30 mil)? Isso é todo o dinheiro livre do senhor, ou fica uma reserva pessoal para viver 6 a 12 meses sem retirada (a primeira retirada só pode acontecer depois de 31/05)?
2. **Presença:** de janeiro a junho de 2027 o senhor mora em Canindé e não tem outro trabalho, aulas, propriedade ou atividade que exija viagem? Quantas horas por semana pode garantir no salão (a escala pede ~26 h fixas)?
3. **Substituto:** existe uma pessoa de confiança que cubra o senhor em doença, viagem e almoços?
4. **Marcenaria:** quais itens exatamente entram nos R$ 20 mil? Inclui araras, giratória, cremalheiras, barras e estantes de metal? Em quanto tempo entrega? Aceita data de 29/01 por escrito e saldo só na entrega montada?
5. **Imóvel:** a fachada do cômodo de 3 × 3 m tem vão, janela ou porta de enrolar? A porta de entrada é de vidro? A cobertura é laje? A fachada pega sol da tarde? Há grade de enrolar? Há habite-se e IPTU em dia? A rua alaga ou o fundo tem goteira?
6. **Viagem 1:** aceita mudar para quinta 04/02, com a gerente, ou prefere antecipar a contratação dela para 25/01?
7. **Vitrine × feed:** se o engenheiro liberar a vitrine por até ~R$ 5,3 mil, aceita renegociar o escopo dos R$ 5.000 da profissional do feed para pagar a vitrine?
8. **Estoque do Sul:** aceita abrir com ~70% de Fortaleza e deixar Rudély e Bella Herança para a 1ª reposição? Aceita **não** fechar o O/I em janeiro?
9. **Contador (até 08/01):** qual o ICMS de entrada (% e artigo)? A loja pode se credenciar para pagar no dia 20? Canindé dispensa o alvará para o CNAE 4781-4/00? Exige habite-se?
10. **Horário:** aceita testar o fechamento às 18h de segunda a sexta se, em março, as vendas depois das 16h passarem de 15% do dia?
11. **Ar-condicionado:** os splits já existem? A loja vai trabalhar de porta fechada (vidro com mola)?
12. **Seguro:** aceita contratar o seguro de incêndio e roubo a partir de 25/01, quando chega a primeira mercadoria?

---

## RESUMO PARA O ORQUESTRADOR

**Agente 8 (Revisor), 11/12/2026. Veredito: EXECUTAR COM AJUSTES.**

1. **Contas e espaço:** a conta fecha (R$ 142.239 confere; o caixa cobre a marcenaria e o estoque **se os R$ 30 mil entrarem até 01/02**). O estoque cabe (510 expostas + ~460 no estoque com 3 estantes, contra 650 peças), e o layout usa bem os 23 m.
2. **P1 (alto):** não há cronograma único. `cronograma-instalacao.md` ainda é a v1 (seminovos, vão da vitrine). Marcenaria fechada em 12/01 e entregue em 02–05/02, com Carnaval, vistoria em 19/02 e alvará em 26/02: zero folga. Cada semana de atraso custa ≈ R$ 3,9 mil. **Fazer o cronograma-mestre; marcenaria contratada até 07/01 com entrega em 29/01.**
3. **P2 (alto):** a folga é ilusória. O escopo da marcenaria é [PREMISSA] e inclui R$ 6.107 de itens de metal. Grade de enrolar, seguro de jan–fev e laudo não estão orçados. Exposição de R$ 6–14,6 mil contra R$ 7,8 mil de folga.
4. **P3 (alto):** o ticket de R$ 160,71 é frágil. Com R$ 130, o equilíbrio vai a 6,6 vendas/dia e o lucro realista cai de R$ 34 mil para < R$ 10 mil/ano. Antecipar o gatilho de contingência para 20/03, limitar o premium a 15% e medir entradas, conversão, ticket e grade desde o dia 1.
5. **P4 (alto):** a Viagem 1 (35% do estoque) sozinho e antes das estantes. Mudar para 04/02 com a gerente (custo zero).
6. **P5 (médio):** 55% do estoque no Sul (ICMS de 16,25% + frete; o Agente 4 precificou com 10%). Sem as marcas, a loja abre com 342 peças (< 350, "vazia"). Inverter para ~70% Fortaleza.
7. **P6 (médio):** o corte da vitrine (−R$ 4.450) quebra os planos dos Agentes 2, 6 e 7. Avaliar o vão até 08/01 e financiar com o escopo do feed (R$ 5 mil).
8. **P7 (médio):** o dono tem ~26 h/semana fixas no salão e não tem substituto. Precisa de uma 3ª pessoa e de poderes delegados à gerente.
9. **P8 (médio):** respostas do contador até 08/01: ICMS, dispensa de alvará, habite-se, carro de som. Acrescentar a etiquetagem têxtil no recebimento. Conflito da porta aberta (Bombeiros) com a porta fechada (ar-condicionado).
10. **P9 e P10 (baixo):** O/I do Sul sem dados (não fechar em janeiro); 50+ sem linha; cofre e nobreak devolvidos (+R$ 750); estoque fora do chão; seguro desde 25/01.
11. **[DEPENDE DE]:**
    - Agente 5: refazer o Investimento com o escopo real, o seguro, o cofre e o nobreak, e o gatilho em 20/03;
    - Agente 4: ICMS no preço, mix 70/30, O/I por pronta entrega;
    - Agente 2: cronograma v3 com a marcenaria;
    - Agentes 6 e 7: alinhar 48%, as datas da gerente, a vitrine e o "[NOME]".
12. **Antes de gastar:** 12 perguntas ao dono, na seção anterior. As mais urgentes são a 1 (dinheiro), a 2 (presença), a 4 (marcenaria) e a 9 (contador).
