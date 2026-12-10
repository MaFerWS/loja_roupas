# Agente 4: plano de compras do estoque inicial

> Loja de moda feminina adulta, Centro de Canindé (CE). Período do plano: 04/01 a 03/04/2027. Inauguração no sábado, **27/02/2027**.
> Base: `contexto/contexto-comum.md` e `contexto/respostas-do-dono.md` (versão de 10/12/2026). As respostas do dono valem mais.
> Não havia briefing do orquestrador (`entregas/resumos/00-orquestrador-briefing.md`). Segui o arquivo do Agente 4 e as respostas do dono.
> **Todos os preços de atacado são ESTIMATIVA.** Foram tirados da faixa de custo médio do contexto e da minha experiência de compra. Nenhuma marca nem fábrica passou tabela. Antes de fechar qualquer pedido, o dono troca cada custo pelo da tabela real do fornecedor. Se o custo real mudar, o preço de venda muda junto, pela regra de `precificacao.md`.

Arquivos desta entrega:
- `plano-compras-inicial.md`: este arquivo (orçamento, quantidades, grade e a coleção certa para a abertura)
- `roteiro-fortaleza.md`: as duas viagens de compra a Fortaleza
- `ficha-avaliacao-fabrica.md`: como escolher as 2 ou 3 fábricas fixas
- `cadastro-marcas.md`: passo a passo para Lunender, Rudély, Lenis, Rovitex e Bella Herança
- `precificacao.md`: tabela e regra de preço
- `calendario-compras.md`: calendário dos 90 dias e desembolso semana a semana
- `regras-estoque.md`: uma página para o dono e a vendedora, com a regra de promoção

---

## 1. O resumo em 6 números

| Item | Valor | Tipo |
|---|---|---|
| Peças do estoque inicial | **648 peças** | ESTIMATIVA |
| Custo das peças (preço de atacado) | **R$ 24.412** | ESTIMATIVA |
| Verba de ajuste na 2ª viagem (furos de grade, peça branca, tendência) | R$ 588 | ESTIMATIVA |
| **Total do estoque inicial em peças** | **R$ 25.000** | igual ao teto do dono |
| Frete das marcas + ICMS de entrada + 2 viagens | ≈ R$ 2.403 | ESTIMATIVA; o ICMS depende do contador |
| Valor de venda do estoque (preço cheio) | **R$ 62.890** | ESTIMATIVA |
| Reserva para a 1ª reposição (não se gasta antes da abertura) | **R$ 3.500** | ESTIMATIVA |

- **Divisão por origem:** marcas com coleção R$ 13.416 (**55%**, 306 peças); fábricas e polos de Fortaleza R$ 10.996 (**45%**, 342 peças).
- **Custo médio:** R$ 37,67 por peça. **Preço médio:** R$ 97,05. O markup sobre o preço de atacado é 2,58×. Sobre o custo final, já com frete e ICMS, fica em ≈ 2,35×.
- **O que o dono paga pelo estoque inicial:** ≈ R$ 27.400 (R$ 25.000 em peças + frete + ICMS + viagens). Desse total, R$ 22.136 saem na semana de 25 a 31/01 e o resto na semana de 15 a 21/02 (ver `calendario-compras.md`).

**Por que 648 peças e não mais?** O dono quer a loja enxuta e repor com frequência. Com 648 peças, cada modelo entra em 1 grade, poucas vezes em 2. Assim a loja aprende rápido o que a cliente de Canindé compra, sem empatar dinheiro em peça que pode encalhar. Uma loja de ~129 m² com 648 peças fica bem abastecida e sem cara de depósito. Um bom número de trabalho é ≈ 450 peças expostas e ≈ 200 no estoque. O Agente 2 precisa confirmar se as araras comportam isso [DEPENDE DE: Agente 2].

---

## 2. Divisão do orçamento por categoria

| Categoria | Modelos | Peças | % peças | Custo total | Custo médio | Valor de venda | Preço médio | Markup s/ atacado |
|---|---|---|---|---|---|---|---|---|
| Blusas e regatas | 20 | 139 | 21,5% | R$ 3.224 | R$ 23,19 | R$ 8.376 | R$ 60,26 | 2,60× |
| Vestidos | 15 | 90 | 13,9% | R$ 3.450 | R$ 38,33 | R$ 8.991 | R$ 99,90 | 2,61× |
| Calças e jeans | 10 | 78 | 12,0% | R$ 4.242 | R$ 54,38 | R$ 10.612 | R$ 136,05 | 2,50× |
| Shorts e saias | 10 | 60 | 9,3% | R$ 1.836 | R$ 30,60 | R$ 4.734 | R$ 78,90 | 2,58× |
| Conjuntos casuais | 9 | 54 | 8,3% | R$ 2.394 | R$ 44,33 | R$ 6.205 | R$ 114,90 | 2,59× |
| Conjuntos de alfaiataria de entrada | 8 | 48 | 7,4% | R$ 2.616 | R$ 54,50 | R$ 6.655 | R$ 138,65 | 2,54× |
| Plus size (G1–G4) | 16 | 99 | 15,3% | R$ 4.098 | R$ 41,39 | R$ 10.445 | R$ 105,51 | 2,55× |
| Moda modesta | 9 | 54 | 8,3% | R$ 2.244 | R$ 41,56 | R$ 6.055 | R$ 112,12 | 2,70× |
| Acessórios femininos | 12 | 26 | 4,0% | R$ 308 | R$ 11,85 | R$ 817 | R$ 31,44 | 2,65× |
| **Total** | **113** | **648** | 100% | **R$ 24.412** | R$ 37,67 | **R$ 62.890** | R$ 97,05 | 2,58× |

- Os percentuais seguem o mix do contexto (versão de 10/12/2026): plus size em 15%, sem moda íntima, alfaiataria de entrada vendida de R$ 130 a R$ 150.
- **Conjunto conta como 1 peça**, porque tem 1 código, 1 etiqueta e 1 preço.
- O custo médio das marcas é maior que o das fábricas de Fortaleza. Por isso o preço médio de algumas categorias ficou um pouco acima da tabela do contexto. A cliente classe C continua tendo peça de entrada em todas as categorias (ver as faixas no item 5).

---

## 3. Divisão por fornecedor (só moda feminina adulta)

> Regra para todos: **pedir só a linha feminina adulta.** A Lunender (Grupo Lunelli) e a Rovitex também têm linhas infantis, e a Rudély tem linha masculina. Nada disso entra no pedido.

| Fornecedor | Origem | Peças | Custo | % do custo | Valor de venda | Quando compra/chega |
|---|---|---|---|---|---|---|
| Lunender | Marca, SC | 78 | R$ 3.246 | 13,3% | R$ 8.752 | pedido 25–29/01, chega até 19/02 |
| Rudély | Marca, SC | 66 | R$ 2.550 | 10,4% | R$ 6.833 | pedido 25–29/01, chega até 19/02 |
| Lenis Jeans | Marca [CONFIRMAR estado] | 60 | R$ 3.336 | 13,7% | R$ 8.334 | pedido 25–29/01, chega até 19/02 |
| Rovitex | Marca, SC | 60 | R$ 2.400 | 9,8% | R$ 6.294 | pedido 25–29/01, chega até 19/02 (frete grátis acima de R$ 1.500) |
| Bella Herança | Marca [CONFIRMAR estado] | 42 | R$ 1.884 | 7,7% | R$ 5.156 | pedido 25–29/01, chega até 19/02 (mínimo de 10 peças) |
| **Subtotal marcas** | | **306** | **R$ 13.416** | **55,0%** | R$ 35.369 | |
| Destak | Fábrica, Fortaleza | 102 | R$ 2.712 | 11,1% | R$ 6.770 | Viagem 1, qui 28/01 (mínimo de R$ 300) |
| Kjota Plus Size | Fábrica, Fortaleza | 57 | R$ 2.166 | 8,9% | R$ 5.409 | Viagem 1, qui 28/01 |
| Q'chick Jeans | Fábrica, Fortaleza | 36 | R$ 1.488 | 6,1% | R$ 3.716 | Viagem 1, qui 28/01 |
| MS Brand | Fábrica, Fortaleza | 42 | R$ 2.154 | 8,8% | R$ 5.396 | Viagem 1, qui 28/01 |
| Girls Chick | Fábrica, Fortaleza | 79 | R$ 2.168 | 8,9% | R$ 5.412 | Viagem 2, qui 18/02 |
| Boxes dos polos (Estação/Centro Fashion) | Fortaleza | 26 | R$ 308 | 1,3% | R$ 817 | Viagem 2, qui 18/02 |
| **Subtotal Fortaleza** | | **342** | **R$ 10.996** | **45,0%** | R$ 27.521 | |
| Verba de ajuste (Viagem 2) | Fortaleza | ~15 | R$ 588 | | | qui 18/02 |
| **TOTAL** | | **≈ 660** | **R$ 25.000** | | | |

**A linha de produto de cada fábrica de Fortaleza é [PREMISSA].** O contexto traz só os nomes. Distribuí as categorias pelo perfil sugerido pelo nome: Kjota é plus size, Q'chick é jeans e Girls Chick é jovem. Destak e MS Brand ficaram com o básico e a alfaiataria. Na semana de 11 a 15/01, o dono confirma pelo WhatsApp de cada fábrica o que ela realmente produz. Se uma fábrica não tiver a categoria, a quantidade passa para uma reserva da mesma categoria:

| Se faltar... | Reserva (fábricas do contexto) |
|---|---|
| Básico, vestidos, conjuntos (Destak) | Famel, Verano, Moda Colmeia |
| Alfaiataria de entrada (MS Brand) | GRAMMD, Famel |
| Jovem (Girls Chick) | Verano, Moda Outlet |
| Plus size (Kjota) | Rovitex (aumentar a parte plus do pedido) |
| Jeans (Q'chick) | Lenis (aumentar o pedido) |

**Por que tão poucos fornecedores?** O dono não quer garimpar coleção. Por isso a lista tem **5 marcas**, que mandam catálogo e o dono só escolhe quantidades, e **5 fábricas**. Depois da Viagem 1, as fábricas viram **2 ou 3 fixas** (ver `ficha-avaliacao-fabrica.md`), que mandam as novidades por WhatsApp e despacham para Canindé. A partir daí, o dono não precisa ir a Fortaleza a cada reposição.

---

## 4. Plano detalhado: categoria × fornecedor × modelos × grade

Leia assim: **4 modelos × 1 cor × grade P1 M2 G2 GG1 (6 peças) = 24 peças.** "Mk" é o markup sobre o preço de atacado. "Mk final" é o markup sobre o custo já com frete e ICMS (marcas: +6% de frete e +10% de ICMS [PREMISSA]; Rovitex: só +10%, porque o frete é grátis; Fortaleza: +3% de viagem e transporte).

### 4.1 Marcas com coleção (55%)

| Fornecedor | Categoria | O que é | Modelos | Cores/modelo | Grade | Peças | Custo un. | Custo total | Preço venda | Venda total | Mk | Mk final |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lunender | Blusas e regatas | Blusa/regata de malha e viscose | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 30,00 | R$ 720 | R$ 79,90 | R$ 1.918 | 2,66× | 2,30× |
| Lunender | Vestidos | Vestido curto/midi de malha e viscose | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 48,00 | R$ 1.152 | R$ 129,90 | R$ 3.118 | 2,71× | 2,33× |
| Lunender | Conjuntos casuais | Blusa + short/saia | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 55,00 | R$ 990 | R$ 149,90 | R$ 2.698 | 2,73× | 2,35× |
| Lunender | Shorts e saias | Short de tecido/linho | 2 | 1 | P1 M2 G2 GG1 | 12 | R$ 32,00 | R$ 384 | R$ 84,90 | R$ 1.019 | 2,65× | 2,29× |
| Rudély | Blusas e regatas | Blusa de malha, estampada e lisa | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 28,00 | R$ 672 | R$ 74,90 | R$ 1.798 | 2,68× | 2,31× |
| Rudély | Vestidos | Vestido midi/longo de viscose | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 45,00 | R$ 810 | R$ 119,90 | R$ 2.158 | 2,66× | 2,30× |
| Rudély | Conj. alfaiataria de entrada | Blazer/colete + calça ou short | 2 | 1 | P1 M2 G2 GG1 | 12 | R$ 56,00 | R$ 672 | R$ 149,90 | R$ 1.799 | 2,68× | 2,31× |
| Rudély | Shorts e saias | Saia midi/curta | 2 | 1 | P1 M2 G2 GG1 | 12 | R$ 33,00 | R$ 396 | R$ 89,90 | R$ 1.079 | 2,72× | 2,35× |
| Lenis Jeans | Calças e jeans | Wide leg, mom, flare, skinny, reta, cintura alta | 6 | 1 lavagem | 36:1 38:2 40:2 42:2 44:1 | 48 | R$ 60,00 | R$ 2.880 | R$ 149,90 | R$ 7.195 | 2,50× | 2,15× |
| Lenis Jeans | Shorts e saias | Short jeans | 2 | 1 | 36:1 38:2 40:2 42:1 | 12 | R$ 38,00 | R$ 456 | R$ 94,90 | R$ 1.139 | 2,50× | 2,15× |
| Rovitex | Plus size | 3 blusas, 3 vestidos, 1 calça | 7 | 1 | G1 2 · G2 2 · G3 2 | 42 | R$ 46,00 | R$ 1.932 | R$ 119,90 | R$ 5.036 | 2,61× | 2,37× |
| Rovitex | Blusas e regatas | Blusa básica/estampada | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 26,00 | R$ 468 | R$ 69,90 | R$ 1.258 | 2,69× | 2,44× |
| Bella Herança | Moda modesta | Vestido midi/longo com manga | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 50,00 | R$ 1.200 | R$ 139,90 | R$ 3.358 | 2,80× | 2,41× |
| Bella Herança | Moda modesta | Saia longa/midi | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 38,00 | R$ 684 | R$ 99,90 | R$ 1.798 | 2,63× | 2,27× |
| **Subtotal** | | | **47** | | | **306** | | **R$ 13.416** | | **R$ 35.369** | | |

### 4.2 Fábricas e polos de Fortaleza (45%)

| Fornecedor | Categoria | O que é | Modelos | Cores/modelo | Grade | Peças | Custo un. | Custo total | Preço venda | Venda total | Mk | Mk final |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Destak | Blusas e regatas | Blusa básica/estampada, regata | 4 | **2** | P1 M2 G2 GG1 | 48 | R$ 18,00 | R$ 864 | R$ 44,90 | R$ 2.155 | 2,49× | 2,42× |
| Destak | Vestidos | Vestido curto/midi | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 32,00 | R$ 768 | R$ 79,90 | R$ 1.918 | 2,50× | 2,42× |
| Destak | Conjuntos casuais | Conjunto de malha/viscose | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 40,00 | R$ 720 | R$ 99,90 | R$ 1.798 | 2,50× | 2,42× |
| Destak | Moda modesta | Saia midi/longa | 2 | 1 | P1 M2 G2 GG1 | 12 | R$ 30,00 | R$ 360 | R$ 74,90 | R$ 899 | 2,50× | 2,42× |
| Kjota Plus Size | Plus size | Blusa, vestido, conjunto, calça | 9 | 1 | G1 2 · G2 2 · G3 2 (+G4 1 em 3 modelos) | 57 | R$ 38,00 | R$ 2.166 | R$ 94,90 | R$ 5.409 | 2,50× | 2,42× |
| Q'chick Jeans | Calças e jeans | Calça jeans de entrada | 3 | 1 lavagem | 36:1 38:2 40:2 42:2 44:1 | 24 | R$ 48,00 | R$ 1.152 | R$ 119,90 | R$ 2.878 | 2,50× | 2,43× |
| Q'chick Jeans | Shorts e saias | Short jeans | 2 | 1 | 36:1 38:2 40:2 42:1 | 12 | R$ 28,00 | R$ 336 | R$ 69,90 | R$ 839 | 2,50× | 2,42× |
| MS Brand | Conj. alfaiataria de entrada | Blazer/colete + calça/short | 6 | 1 | P1 M2 G2 GG1 | 36 | R$ 54,00 | R$ 1.944 | R$ 134,90 | R$ 4.856 | 2,50× | 2,43× |
| MS Brand | Calças e jeans | Calça pantalona de tecido | 1 | 1 | P1 M2 G2 GG1 | 6 | R$ 35,00 | R$ 210 | R$ 89,90 | R$ 539 | 2,57× | 2,49× |
| Girls Chick | Blusas e regatas | Blusa/cropped jovem | 5 | 1 | P1 M2 G2 | 25 | R$ 20,00 | R$ 500 | R$ 49,90 | R$ 1.248 | 2,50× | 2,42× |
| Girls Chick | Vestidos | Vestido jovem | 4 | 1 | P1 M2 G2 GG1 | 24 | R$ 30,00 | R$ 720 | R$ 74,90 | R$ 1.798 | 2,50× | 2,42× |
| Girls Chick | Conjuntos casuais | Cropped + short/saia | 3 | 1 | P1 M2 G2 GG1 | 18 | R$ 38,00 | R$ 684 | R$ 94,90 | R$ 1.708 | 2,50× | 2,42× |
| Girls Chick | Shorts e saias | Saia/short de tecido | 2 | 1 | P1 M2 G2 GG1 | 12 | R$ 22,00 | R$ 264 | R$ 54,90 | R$ 659 | 2,50× | 2,42× |
| Boxes dos polos | Acessórios | Bolsa/pochete | 2 | 3 | tamanho único | 6 | R$ 28,00 | R$ 168 | R$ 69,90 | R$ 419 | 2,50× | 2,42× |
| Boxes dos polos | Acessórios | Cinto, bijuteria, lenço | 10 | 2 | tamanho único | 20 | R$ 7,00 | R$ 140 | R$ 19,90 | R$ 398 | 2,84× | 2,76× |
| **Subtotal** | | | **54** | | | **342** | | **R$ 10.996** | | **R$ 27.521** | | |

**Verba de ajuste: R$ 588 (Viagem 2, 18/02).** Ela cobre três usos: (a) tapar furos de grade das marcas, caso a pronta entrega chegue sem algum tamanho; (b) 6 a 8 peças brancas e leves para a romeira; (c) 1 ou 2 modelos que estejam vendendo muito nos polos naquela semana. **Não é dinheiro extra:** se não houver necessidade, não se gasta.

---

## 5. Faixas de preço do estoque inicial

| Faixa | Preços | Peças | % | Para quem |
|---|---|---|---|---|
| Entrada | até R$ 69,90 | 141 | 22% | a cliente que entra "só para olhar", a jovem que compara com o app e o "presente rápido" |
| Médio | R$ 74,90 a R$ 119,90 | 345 | 53% | o grosso da venda: classe C, 25 a 50 anos, paga em 3x a 5x |
| Premium | R$ 129,90 a R$ 149,90 | 162 | 25% | jeans de marca, alfaiataria de entrada, vestido de marca e vestido modesto de festa |

Nenhuma peça passa de R$ 149,90, porque a cliente do contexto aceita de R$ 40 a R$ 140. Em 5x, a peça mais cara sai por R$ 29,98 por mês. O jeans Lenis a R$ 149,90 é a única linha acima de R$ 140 com volume (48 peças). Se ele girar devagar nos primeiros 30 dias, a recompra de jeans passa a ser da Q'chick (R$ 119,90).

---

## 6. Grade de tamanhos: por que é assim e como evita encalhe

| Categoria | Grade inicial por modelo e cor | Modelos | Cores | Por quê |
|---|---|---|---|---|
| Blusas e regatas (adulta) | P1 M2 G2 GG1 = 6 | 15 | 1 (2 no básico da Destak) | M e G são ~2/3 da venda da mulher de 25 a 50 anos no interior. P e GG entram com 1 peça, só para "ter o tamanho" |
| Blusas jovens / cropped | P1 M2 G2 = 5 | 5 | 1 | A jovem quase não usa GG em cropped |
| Vestidos | P1 M2 G2 GG1 = 6 | 15 | 1 | Muitos modelos e poucas peças de cada: vestido é a peça em que a cliente menos aceita "igual ao da vizinha" |
| Calças jeans | 36:1 38:2 40:2 42:2 44:1 = 8 | 9 | 1 lavagem | 38 a 42 concentram a venda. O 46 entra só na reposição, se pedirem (e a partir do 46 a cliente vai para o plus) |
| Shorts jeans | 36:1 38:2 40:2 42:1 = 6 | 4 | 1 | Short vende menos no tamanho grande |
| Shorts, saias, conjuntos, alfaiataria | P1 M2 G2 GG1 = 6 | 25 | 1 | Mesma lógica das blusas |
| Moda modesta | P1 M2 G2 GG1 = 6 | 9 | 1 | Cliente mais madura, com M e G fortes. GG1 obrigatório |
| **Plus size** | **G1 2 · G2 2 · G3 2 = 6** (G4 1 só em 3 modelos da Kjota) | 16 | 1 | **G1 a G3 primeiro, como foi pedido.** O G4 é o tamanho que mais encalha quando é comprado "no escuro". Ele entra aos poucos e cresce se for pedido (anotar no caderno de pedidos) |
| Acessórios | tamanho único | 12 | 2–3 | Sem grade |

**Como essa grade evita encalhe:**
1. **Muitos modelos e 1 grade de cada** (113 modelos em 648 peças) em vez de poucos modelos com muitas peças. Se um modelo não vender, encalham 6 peças, não 30.
2. **1 cor por modelo** na abertura. A segunda cor só entra quando o modelo provar que vende (curva A). A exceção é o básico da Destak, que já entra em 2 cores porque é peça de giro certo.
3. **Tamanho das pontas (P, GG, 36, 44, G4) com 1 peça só.** É onde a sobra acontece.
4. **Reposição por "grade quebrada":** quando o M e o G de um modelo bom acabam, repõe só M e G, não a grade inteira.
5. **Grade aberta nas fábricas.** Em Fortaleza, muita fábrica vende "pacote fechado" (ex.: 1 P, 1 M, 1 G, ou 3 M). Peça para montar a grade (P1 M2 G2 GG1). Se não aceitar, compre o pacote só do modelo bom e compense a grade com outro modelo.

---

## 7. Coleção certa para a abertura em 27/02/2027

**A situação:** em fevereiro, as marcas do Sul estão no fim do Alto Verão e começando a entregar o Outono/Inverno. Em Canindé, o calor continua: fevereiro e março são quentes e chuvosos, e "inverno" no sertão quer dizer chuva, não frio. A loja precisa abrir com **cara de verão e um toque de estação nova**.

**Proporção para a abertura (ESTIMATIVA):** ~75% verão e alto verão + ~25% "outono leve".
- "Outono leve" é: manga 3/4 ou longa em **malha fina e viscose** (nunca moletom, tricô pesado ou casaco), cores terrosas (caramelo, verde-oliva, vinho, off-white), jeans, alfaiataria de linho/viscose.

### 7.1 O que pedir aos representantes (pronta entrega)

| Marca | Pedir | Evitar |
|---|---|---|
| Lunender | Pronta entrega do Alto Verão 2027 (malha, viscose, linho) + as primeiras peças leves do Outono/Inverno 2027 que já estiverem prontas (manga 3/4, cores terrosas) | Inverno pesado, linha infantil |
| Rudély | Pronta entrega feminina de verão + alfaiataria leve. Perguntar por **ponta de estoque** do verão (custo menor) | Linha masculina |
| Lenis Jeans | Jeans de linha contínua (wide leg, mom, flare, skinny), que vende o ano inteiro, e short jeans de verão | Lavagem escura demais e muitos rasgos |
| Rovitex | Plus size G1–G3 de verão (vestido, blusa de viscose) + básicos femininos. Fechar acima de R$ 1.500 para ganhar o frete grátis | Linha infantil e masculina |
| Bella Herança | Vestidos midi/longos com manga curta ou 3/4 em tecido leve e saias longas (mínimo de 10 peças) | Tecidos grossos de inverno |

Pedido da ponta de estoque: se o representante oferecer verão com desconto (ponta de estoque ou "saldo"), **aceite só tamanho M e G** e só modelo que caberia no pedido normal. Peça barata que não vende continua sendo encalhe.

### 7.2 O que comprar em Fortaleza para chegar até 20/02
- **Viagem 1 (qui 28/01):** o "esqueleto" da loja. Básico da Destak, plus size da Kjota, jeans da Q'chick e alfaiataria da MS Brand. É a compra mais segura: peças de giro contínuo, que não dependem de moda.
- **Viagem 2 (qui 18/02):** a parte "de moda", comprada o mais perto possível da abertura para chegar fresca. Jovem da Girls Chick, acessórios dos polos e verba de ajuste para os furos das marcas. A mercadoria volta no carro do dono no mesmo dia, ou chega no máximo em 20/02 por transportadora ou ônibus.

### 7.3 Até quando fechar o pedido de Outono/Inverno 2027
- **[PREMISSA] Fechar até sexta, 29/01/2027**, junto com o 1º pedido de pronta entrega, com entrega em duas partes: **~15/03** (outono) e **~15/04** (Dia das Mães). Motivo: as marcas do Sul costumam encerrar a venda de Inverno entre janeiro e fevereiro para programar a produção. **A data exata de cada marca precisa ser perguntada ao representante na primeira ligação (05 a 08/01).** Se alguma já tiver encerrado, a compra de O/I dessa marca passa a ser feita por pronta entrega em março e abril.
- **Valor pequeno de propósito: R$ 5.000** (Lunender R$ 1.200, Lenis R$ 1.200, Rudély R$ 1.000, Rovitex plus R$ 800, Bella Herança R$ 800). A loja ainda não terá nenhum dado de venda. É melhor completar depois com pronta entrega e Fortaleza do que prender dinheiro em coleção antecipada.
- Foco do O/I: jeans, malha de manga longa leve, alfaiataria e **vestidos e blusas para o Dia das Mães** (09/05).

---

## 8. Riscos do plano de compras e plano B

| Risco | Efeito | Plano B |
|---|---|---|
| CNPJ e inscrição estadual saírem depois de 22/01 [DEPENDE DE: Agente 1] | As marcas não faturam, a mercadoria chega depois de 20/02 | Reservar a pronta entrega (pré-pedido) até 15/01. Se o CNPJ só sair depois de 29/01, transferir Rudély e Bella Herança (R$ 4.434) para Fortaleza (Destak, MS Brand, Moda Colmeia) e manter só Lunender, Lenis e Rovitex |
| Carnaval (09/02) atrasar a transportadora | Mercadoria do Sul chega na semana da abertura | Pedido faturado até 29/01; cobrar o rastreio em 05/02; data-limite de chegada em 19/02; o que não chegar é coberto pela verba de ajuste |
| Pronta entrega sem a grade completa | Modelo bom sem M ou G | Aceitar a grade quebrada só se tiver M e G; senão, trocar de modelo |
| ICMS de entrada maior que os 10% da [PREMISSA] | Custo final maior e markup menor | Recalcular pela regra de `precificacao.md`. Se o markup final ficar abaixo de 2,0×, diminuir a parte das marcas do Sul na reposição |
| Fábrica de Fortaleza sem nota fiscal | Mercadoria sem nota fiscal de entrada, um problema fiscal | Nota fiscal é critério eliminatório (ver a ficha) |
