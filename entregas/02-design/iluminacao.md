# Agente 2 · Design: plano de iluminação

> Versão 1, de 10/12/2026. Desenho: `planta-iluminacao-clima.svg`. Custos em `lista-mobiliario.md` (bloco B).
> [PREMISSA] Pé-direito livre de pelo menos 2,80 m e forro que aceite fixação. A potência e o fluxo são de catálogo típico (ESTIMATIVA) e serão conferidos no produto comprado.

## Regras gerais

- **Uma só temperatura de cor dentro da loja: 4.000 K (branco neutro).** O motivo: a cliente vê a peça na arara, no provador e no espelho com a mesma cor, e assim não leva susto em casa nem devolve. No calor de Canindé, o branco neutro também "refresca" visualmente, enquanto a luz amarela de 2.700 K esquenta. Só a fachada usa 3.000 K, mais acolhedora à noite.
- **IRC:**
  - ≥ 90 nos provadores, na vitrine e na parede focal, onde a cliente decide.
  - ≥ 80 no restante.
  - Nunca usar 6.500 K (luz "fria" de escritório), que deixa a roupa azulada e a pele sem vida.
- **Camadas:**
  1. Luz geral no eixo central, linear, que conduz o olhar até o fundo.
  2. Luz de produto: trilhos e spots mirando as paredes.
  3. Luz de destaque: vitrine e fundo, mais forte que o restante, para atrair.

## Tabela de luminárias

| Camada | Tipo | Qtd | Potência unit. | Posição | Função |
|---|---|---|---|---|---|
| Geral | Luminária linear LED de sobrepor, 1,20 m, 4.000 K, ~3.600 lm | 10 | 36 W | Eixo central (x = 3,00), de y 3,6 a 17,4, com 0,20 m entre peças | Luz de fundo da loja e "linha de fuga" para o fundo |
| Geral | idem | 2 | 36 W | Lounge dos provadores (x = 4,60; y 19–21,8) | Espera e acesso ao WC |
| Produto | Trilho eletrificado | 2 × 14 m | — | x = 1,20 e x = 4,80, de y 3,4 a 17,3 | A 1,20 m de cada parede: o spot bate a ~35° na roupa, sem ofuscar quem está no corredor |
| Produto | Spot de trilho LED, 4.000 K, facho de 24–36°, IRC ≥ 80 | 30 (15 por trilho, a cada ~0,95 m) | 12 W | Nos trilhos, mirando a 2/3 da altura da roupa (~1,30 m). 4 deles mirando as mesas e os manequins centrais | Faz a roupa "acender" na parede; com ~600–900 lux no produto, a parede fica mais clara que o corredor e chama a cliente |
| Destaque | Spot de trilho LED, 4.000 K, IRC ≥ 90, facho estreito de 24° | 4 | 20 W | Trilho de 3 m na vitrine (y = 0,95), mirando cada manequim em diagonal (de cima, à frente e do lado) | Com sol de meio-dia, a vitrine precisa de ~1.500+ lux para competir com a rua |
| Destaque | idem | 3 | 20 W | Fundo, a 0,60 m da parede focal (y ≈ 16,9) | A luz mais forte do fundo puxa a cliente até lá |
| Provadores | Plafon LED 4.000 K, IRC ≥ 90 | 4 | 18 W | Centro de cada cabine | Luz geral da cabine |
| Provadores | Perfil de LED vertical de 1 m, 4.000 K, IRC ≥ 90 | 4 | 10 W | Ao lado do espelho, a 1,0–2,0 m de altura | Luz **frontal**: tira a sombra do rosto e da barriga. É a luz que mais vende. |
| Apoio | Plafon LED 4.000 K | 4 | 18 W | Estoque (2), apoio (1), WC (1) | Tarefas |
| Fachada | Testeira e placa bandeira com LED interno | 1 + 1 | ~60 W + ~40 W | Fachada | Marca visível à noite |
| Fachada | Arandela ou refletor LED, 3.000 K | 2 | 30 W | Sob a testeira | Lava a fachada com luz e dá sensação de segurança |

## Níveis de luz esperados (ESTIMATIVA)

| Ponto | Nível |
|---|---|
| Piso do salão | ~300 lux de média (linear central + luz que escapa dos spots) |
| Paredes de produto | 600 a 900 lux |
| Vitrine | ≥ 1.500 lux |
| Parede focal do fundo | ~1.000 lux |
| Provadores | ~500 lux no rosto, sem sombra |

## Circuitos sugeridos (o eletricista confirma no quadro trifásico)

| Circuito | O que liga |
|---|---|
| C1 | Luz geral |
| C2 | Trilho esquerdo + parede focal |
| C3 | Trilho direito |
| C4 | Vitrine + fachada, **com timer** |
| C5 | Provadores, estoque, apoio e WC |
| C6 e C7 | Um para cada split (220 V, com disjuntor próprio) |
| C8 | Reserva para um 3º split |

**Timer da vitrine e da fachada:** liga às 17h30 (ou pela fotocélula) e desliga às **22h**. A loja fecha às 17h, mas o Centro e os romeiros circulam à noite. A vitrine acesa é a "loja aberta" depois do expediente.

## Consumo estimado

| Bloco | Potência | Horas por mês | kWh por mês |
|---|---|---|---|
| Luz interna (12 × 36 + 30 × 12 + 7 × 20 + 4 × 28 + 4 × 18) | ≈ 1,12 kW | 234 h (51 h por semana de expediente + 30 min por dia de preparação) | ≈ 261 |
| Vitrine + fachada à noite (4 × 20 + 60 + 40 + 60) | ≈ 0,24 kW | 120 h (4 h × 30 dias) | ≈ 29 |
| **Iluminação, total** | | | **≈ 290 kWh** |
| 2 splits inverter de 24.000 (~2,2 kW cada, a ~70% de uso médio) | ≈ 3,1 kW | 234 h | ≈ 720 |

- Com tarifa comercial de **~R$ 1,00/kWh com impostos (ESTIMATIVA)**, a iluminação custa **~R$ 290 por mês** e os splits **~R$ 720 por mês**.
- **Luz + ar ≈ R$ 1.010 por mês**, acima dos **R$ 855** de energia do plano de referência (valor que incluía tudo). **[DEPENDE DE: Agente 5]**: atualizar o custo fixo com a conta real ou a tarifa da Enel.
- Sobre a tarifa (PESQUISADO, só como contexto): a Aneel aprovou reajuste da Enel Ceará em 22/04/2026, com alta maior para empresas (O Povo e Diário do Nordeste, 22/04/2026). Depois, foi noticiada uma redução média prevista após repactuação (O Povo, 26/08/2026). O valor exato do kWh para a classe B3 não foi lido e deve ser conferido na resolução da Aneel ou numa conta da Enel.

## Onde economizar sem perder vendas

- Spots de IRC ≥ 90 só onde está na tabela; no restante, IRC ≥ 80.
- Comprar trilho e spots no mesmo fornecedor, para o encaixe do adaptador ser compatível (existem padrões diferentes).
- Desligar o C3 (trilho direito) e metade do C1 na primeira meia hora da manhã, enquanto a loja está vazia e sendo arrumada.
