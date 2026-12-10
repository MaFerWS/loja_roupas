# Precificação

## 1. A regra em uma linha
**Preço de venda = custo final da peça × markup da categoria, arredondado para o ",90" mais próximo, sem nunca ficar abaixo de 2,0× o custo final.**

## 2. Custo final: frete e ICMS entram no custo
O preço de atacado não é o custo real. O custo final de cada peça é:

```
Custo final = preço de atacado
            + frete rateado        (valor do frete ÷ peças da nota, ou o % abaixo)
            + ICMS de entrada      (só compras de fora do Ceará, se houver cobrança)
```

| Origem | Frete | ICMS de entrada | Fator sobre o preço de atacado |
|---|---|---|---|
| Fábricas e polos de Fortaleza | 2% a 4% (contexto); usei **3%** (viagem de ~R$ 200 ou despacho) | Compra dentro do CE: [PREMISSA] **0%**. **Confirmar com o contador** | **× 1,03** |
| Marcas de fora do estado (Lunender, Rudély, Lenis, Bella Herança) | 4% a 8% (contexto); usei **6%** | **[PREMISSA] 10%** até o contador confirmar | **× 1,16** |
| Rovitex (frete grátis acima de R$ 1.500) | 0% | [PREMISSA] 10% | **× 1,10** |

**ICMS de entrada: PENDENTE.** Não encontrei uma fonte segura para citar a carga exata. O contexto já registra que o ICMS de entrada no CE para compras de fora do estado está pendente. **Pergunta para o contador do dono:** "Para ME no Simples Nacional, CNAE 4781-4/00, comprando confecção feminina de SC e de outros estados, o Ceará cobra ICMS antecipado ou diferencial na entrada? Qual é a carga sobre o valor da nota? É pago na entrada da mercadoria ou no mês seguinte? E nas compras de fábricas de Fortaleza, há alguma cobrança na entrada?" Usei 10% como premissa. Se a carga real for diferente, troque o fator e refaça o preço: a planilha só multiplica.

Exemplo (blusa Lunender): R$ 30,00 + R$ 1,80 (frete de 6%) + R$ 3,00 (ICMS de 10%) = **R$ 34,80** de custo final × 2,30 = R$ 80,04 → **R$ 79,90** (markup final de 2,30×).

## 3. Markup por categoria (sobre o custo final)

| Categoria | Mínimo | Alvo | Por quê |
|---|---|---|---|
| Blusas e regatas | 2,0× | **2,4–2,5×** | Peça de entrada e de giro. A cliente aceita bem o preço |
| Vestidos | 2,0× | **2,3–2,5×** | |
| Calças e jeans | 2,0× | **2,2–2,4×** | Custo alto e cliente que compara preço de jeans. Margem um pouco menor para o preço não passar de R$ 149,90 |
| Shorts e saias | 2,0× | **2,3–2,5×** | |
| Conjuntos casuais | 2,0× | **2,3–2,5×** | |
| Conjuntos de alfaiataria de entrada | 2,0× | **2,3–2,4×** | **O preço fica entre R$ 129,90 e R$ 149,90 (decisão do dono).** Se o custo final passar de R$ 65, a peça não fecha a conta, então não comprar |
| Plus size | 2,0× | **2,3–2,5×** | Nicho mal atendido na cidade. Não baixar preço por isso, porque a cliente paga por modelagem boa |
| Moda modesta | 2,0× | **2,3–2,5×** | |
| Acessórios femininos | 2,2× | **2,5–3,0×** | Custo baixo e compra por impulso no caixa |

**Por que o mínimo é 2,0×:** com o preço de R$ 100 e o custo de R$ 50, sobram R$ 50. Saem ~20% de custos variáveis (Simples ~4% a 5,3%, cartão 3,5%, descontos 8%, comissão 2%, sacola 1%, conforme o contexto) e ficam ~R$ 30 para pagar salários, energia e contador (não há aluguel, porque o imóvel é próprio) e ainda deixar lucro. Abaixo de 2,0×, cada venda quase não ajuda a pagar a loja. O Agente 5 confirma esses percentuais [DEPENDE DE: Agente 5].

## 4. Preços terminados em ",90"
- Até R$ 30: qualquer ,90 (R$ 19,90, R$ 24,90, R$ 29,90).
- Acima de R$ 30: escada de R$ 5 em R$ 5, terminando em **4,90 ou 9,90** (R$ 44,90 · 49,90 · 54,90 · 69,90 · 74,90 · 79,90 · 89,90 · 94,90 · 99,90 · 119,90 · 129,90 · 134,90 · 139,90 · 149,90).
- Arredonde para o degrau **mais próximo**. Se arredondar para baixo deixar o markup abaixo do mínimo da categoria, suba um degrau.
- **Evite os degraus "psicológicos" errados:** R$ 100,90 parece muito mais caro que R$ 99,90. Ao passar de R$ 99,90, pule direto para R$ 109,90 ou R$ 119,90.

## 5. Faixas de preço da loja

| Faixa | Preços | % das peças (alvo) | No estoque inicial |
|---|---|---|---|
| **Entrada** | até R$ 69,90 | 20% a 25% | 141 peças (22%) |
| **Médio** | R$ 74,90 a R$ 119,90 | 50% a 55% | 345 peças (53%) |
| **Premium** | R$ 129,90 a R$ 149,90 | 20% a 25% | 162 peças (25%) |

Em toda arara de categoria deve haver **pelo menos 1 modelo de entrada**. É ele que faz a cliente parar.

## 6. Tabela de preços do estoque inicial

| Fornecedor | Peça | Atacado | Fator | Custo final | Preço | Markup final | Faixa |
|---|---|---|---|---|---|---|---|
| Destak | Blusa básica/estampada | R$ 18,00 | 1,03 | R$ 18,54 | **R$ 44,90** | 2,42× | Entrada |
| Girls Chick | Blusa/cropped jovem | R$ 20,00 | 1,03 | R$ 20,60 | **R$ 49,90** | 2,42× | Entrada |
| Girls Chick | Saia/short de tecido | R$ 22,00 | 1,03 | R$ 22,66 | **R$ 54,90** | 2,42× | Entrada |
| Rovitex | Blusa básica/estampada | R$ 26,00 | 1,10 | R$ 28,60 | **R$ 69,90** | 2,44× | Entrada |
| Q'chick | Short jeans | R$ 28,00 | 1,03 | R$ 28,84 | **R$ 69,90** | 2,42× | Entrada |
| Polos | Bolsa/pochete | R$ 28,00 | 1,03 | R$ 28,84 | **R$ 69,90** | 2,42× | Entrada |
| Polos | Cinto, bijuteria, lenço | R$ 7,00 | 1,03 | R$ 7,21 | **R$ 19,90** | 2,76× | Entrada |
| Rudély | Blusa de malha | R$ 28,00 | 1,16 | R$ 32,48 | **R$ 74,90** | 2,31× | Médio |
| Destak | Saia midi/longa (modesta) | R$ 30,00 | 1,03 | R$ 30,90 | **R$ 74,90** | 2,42× | Médio |
| Girls Chick | Vestido jovem | R$ 30,00 | 1,03 | R$ 30,90 | **R$ 74,90** | 2,42× | Médio |
| Lunender | Blusa/regata | R$ 30,00 | 1,16 | R$ 34,80 | **R$ 79,90** | 2,30× | Médio |
| Destak | Vestido curto/midi | R$ 32,00 | 1,03 | R$ 32,96 | **R$ 79,90** | 2,42× | Médio |
| Lunender | Short de tecido/linho | R$ 32,00 | 1,16 | R$ 37,12 | **R$ 84,90** | 2,29× | Médio |
| Rudély | Saia midi/curta | R$ 33,00 | 1,16 | R$ 38,28 | **R$ 89,90** | 2,35× | Médio |
| MS Brand | Calça pantalona | R$ 35,00 | 1,03 | R$ 36,05 | **R$ 89,90** | 2,49× | Médio |
| Lenis | Short jeans | R$ 38,00 | 1,16 | R$ 44,08 | **R$ 94,90** | 2,15× | Médio |
| Girls Chick | Conjunto casual | R$ 38,00 | 1,03 | R$ 39,14 | **R$ 94,90** | 2,42× | Médio |
| Kjota | Plus size (G1–G4) | R$ 38,00 | 1,03 | R$ 39,14 | **R$ 94,90** | 2,42× | Médio |
| Bella Herança | Saia longa/midi | R$ 38,00 | 1,16 | R$ 44,08 | **R$ 99,90** | 2,27× | Médio |
| Destak | Conjunto casual | R$ 40,00 | 1,03 | R$ 41,20 | **R$ 99,90** | 2,42× | Médio |
| Rudély | Vestido midi/longo | R$ 45,00 | 1,16 | R$ 52,20 | **R$ 119,90** | 2,30× | Médio |
| Rovitex | Plus size (G1–G3) | R$ 46,00 | 1,10 | R$ 50,60 | **R$ 119,90** | 2,37× | Médio |
| Q'chick | Calça jeans | R$ 48,00 | 1,03 | R$ 49,44 | **R$ 119,90** | 2,43× | Médio |
| Lunender | Vestido curto/midi | R$ 48,00 | 1,16 | R$ 55,68 | **R$ 129,90** | 2,33× | Premium |
| MS Brand | Conjunto de alfaiataria | R$ 54,00 | 1,03 | R$ 55,62 | **R$ 134,90** | 2,43× | Premium |
| Bella Herança | Vestido com manga | R$ 50,00 | 1,16 | R$ 58,00 | **R$ 139,90** | 2,41× | Premium |
| Lunender | Conjunto casual | R$ 55,00 | 1,16 | R$ 63,80 | **R$ 149,90** | 2,35× | Premium |
| Rudély | Conjunto de alfaiataria | R$ 56,00 | 1,16 | R$ 64,96 | **R$ 149,90** | 2,31× | Premium |
| Lenis | Calça jeans | R$ 60,00 | 1,16 | R$ 69,60 | **R$ 149,90** | 2,15× | Premium |

Todos os preços de atacado são **ESTIMATIVA**. Os itens da Lenis (2,15×) estão dentro do alvo de jeans, mas são os primeiros a apertar se o ICMS real passar de 10%. Nesse caso, a recompra de jeans vai para a Q'chick.

## 7. Quem faz e quando
- O **dono** define o preço na conferência da nota (no mesmo dia da chegada), lança no sistema e imprime a etiqueta [DEPENDE DE: Agente 7].
- A vendedora **nunca muda preço** nem dá desconto fora da regra de `regras-estoque.md`.
