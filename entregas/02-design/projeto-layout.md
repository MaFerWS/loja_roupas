# Agente 2 · Design: projeto de layout

> Versão 1, de 10/12/2026. Base: `contexto/contexto-comum.md` e `contexto/respostas-do-dono.md` (de 10/12/2026), a planta do dono (`planta_loja_6x23_revisada.png`) e o arquivo de instruções do Agente 2 (sem moda íntima, estoque inicial de ~640 peças, data-limite de instalação 19/02/2027).
> Desenhos: `planta-baixa.svg` (layout, zonas, circulação) e `planta-iluminacao-clima.svg` (luz e ar-condicionado), na escala 1:50 quando impressos em 320 × 640 mm. O script `gerar-plantas.py` refaz os dois SVG caso alguma medida mude.
> Tarefas 9, 10 e 11 estão em `iluminacao.md`, `moodboard.md` e `fachada.md`. Os custos estão em `lista-mobiliario.md` e o cronograma em `cronograma-instalacao.md`.
> Como ler as coordenadas: **x** é medido da parede esquerda (0) até a direita (6,00 m); **y** é medido da fachada (0) até o fundo (23,00 m).

## 0. Premissas usadas (a confirmar com o dono)

| # | Premissa | Por que é a mais prudente |
|---|---|---|
| P1 | Porta de 0,30 a 2,70 m; pilastra de 2,70 a 3,00 m; cômodo de 3,00 a 6,00 m. Medidas tiradas do desenho. | Nada é encomendado sem medir na obra antes. |
| P2 | Pé-direito livre de pelo menos 2,80 m e forro capaz de receber trilho e luminária. Se o forro for de PVC, a fixação vai na estrutura. | Os trilhos ficam no forro e os splits a 2,60 m de altura. |
| P3 | Abrir vidro na fachada do cômodo da frente **depende de um engenheiro**: é preciso conferir verga e pilastra e emitir ART. | A regra diz que não se mexe em estrutura sem engenheiro. |
| P4 | A porta do WC mede cerca de 0,70 m no desenho e abre para dentro. | No caso pior, ela precisa ser alargada para a acessibilidade. |
| P5 | Paredes laterais cegas, sem janelas (loja de Centro, geminada). | Se houver janela, a exposição muda de lugar. |
| P6 | A pintura geral (paredes brancas) faz parte da obra do dono. O design cobre só a pintura de destaque. | Evita contar a mesma pintura duas vezes. |

---

## 1. Uso do cômodo da frente (3,00 × 3,00 m)

Nota de 1 (ruim) a 5 (ótimo):

| Critério | (a) Vitrine envidraçada para a rua | (b) Caixa e balcão de embalagem | (c) Estoque | (d) Provadores |
|---|---|---|---|---|
| Visibilidade da rua | **5**: dobra a frente "que vende", de 2,40 m (só a porta) para 5,40 m | 1: metade da fachada continua cega | 1: fachada cega | 1: fachada cega (e não pode ter vidro, por privacidade) |
| Segurança | 3: vidro exposto; resolve com vidro laminado ou película de segurança e grade vazada à noite | **5**: o caixa vê a porta | **5**: estoque trancado | 3 |
| Fluxo | **5**: não ocupa o salão; a cliente entra pelo corredor livre | 2: a cliente paga perto da porta e não precisa ir ao fundo; fila na entrada de 3 m | 3: a reposição fica a 20 m dos provadores | 1: fila e "entra e sai" na entrada estreita; ninguém vai ao fundo |
| Custo | 2: obra do vão + vidro (R$ 4.500 a 6.000, ESTIMATIVA, fora do design) + tablado e fundo (R$ 1.000) | 3: abrir vão para o salão | **5**: o cômodo já é fechado | 3: divisórias + vão |
| Efeito em vendas | **5** | 2 | 2 | 1 |
| **Total** | **20** | 13 | 16 | 9 |

**Recomendação: (a) em versão híbrida.**
- **Vitrine de 3,00 × 1,20 m** na frente do cômodo, com tablado de 0,30 m de altura e 3 manequins (1 plus size). O fundo é um trilho com tecido ou lona impressa que se troca a cada campanha.
- **Apoio da equipe de 3,00 × 1,70 m** atrás da vitrine: armário com chave para as funcionárias, mesinha para o lanche (a loja abre das 8h às 17h), embalagens, sacolas e material de vitrine. A porta dá para o "canto cego" do salão (y = 3,00; x 4,90 a 5,70), onde a cliente não olha.
- **Por quê:** numa loja de 6 m de frente com 23 m de fundo, a vitrine é o principal "anúncio grátis". Sem ela, metade da fachada fica muda para quem passa na calçada, num Centro movimentado e perto do Santuário. O cômodo já existe; só é preciso abrir o vidro.
- **Plano B** (se o engenheiro não liberar o vão, ou se o custo da obra não couber): o cômodo vira apoio + estoque de reposição rápida (opção c). A fachada cega recebe um painel de lona com backlight. A "vitrine" passa a ser a dupla de manequins + a mesa de novidades, visíveis pela porta de vidro. Nesse caso o estoque do fundo diminui e o lounge dos provadores cresce.

---

## 2. Zoneamento, da frente para o fundo

| Zona | Faixa (y) | O que expõe | Por que nessa posição (comportamento da cliente) |
|---|---|---|---|
| Vitrine | cômodo, 0–1,20 | 3 manequins, 1 tema por quinzena | Decide em ~3 segundos se a cliente entra. |
| **Z1 Descompressão** | 0–3,00 (só 3,00 m de largura) | **Nada à venda.** Espelho + logo na parede esquerda | Quem entra da rua leva de 2 a 3 m para "ajustar" luz, temperatura e ritmo. Produto nessa faixa não é visto, e a entrada é estreita. |
| **Z2 Novidades** | 3,00–5,50 | Plataforma com 2 manequins (look completo) + mesa 1 de novidades + paredes de novidades dos dois lados | É o primeiro ponto onde o salão "abre" para 6 m. A cliente de Canindé que volta toda semana precisa ver "coisa nova" logo ali, senão conclui que "é tudo igual" e vai embora. |
| **Z3 Casual e jeans** | 5,50–9,50 | Parede esquerda: blusas e regatas (2 alturas). Parede direita: jeans, calças, shorts e saias. Mesa 2: jeans dobrado | Categorias de maior giro (blusas 22% + jeans 12% + shorts e saias 9%) e **preço de entrada visível (R$ 49,90)**. Para a cliente de classe C, ver logo na frente que "cabe no bolso" tira o medo de loja cara e a faz continuar andando. |
| **Z4 Vestidos e conjuntos** | 9,50–12,50 | Parede esquerda: vestidos (os longos ficam na parede). Parede direita: conjuntos casuais. Arara dupla central + busto | É a categoria mais colorida e "fotogênica": funciona como gancho visual no meio da perspectiva de quem olha da porta. |
| **Z5 Plus size, modesta e trabalho** | 12,50–14,50 (paredes até 17,50) | Parede esquerda: **plus size** (12,5–15,5) e **moda modesta** (15,5–17,5). Parede direita: **conjuntos de alfaiataria** (12,0–13,8). Arara dupla plus/modesta + manequim plus | São categorias de **destino**: a cliente vem procurando por elas, porque o plus size é mal atendido na cidade. Quem procura atravessa a loja inteira e passa por tudo. Ficam perto dos provadores, o que dá privacidade (a cliente plus prefere provar com discrição). A servidora tem pressa: a alfaiataria fica a 2 m do caixa e dos provadores. |
| **Z6 Acessórios, caixa e promoção** | 14,50–17,60 | Nichos de acessórios + expositor no balcão; caixa na parede direita; arara giratória de promoção; parede PROMO (16,6–18,4) | O acessório de R$ 29,90 junto do caixa é a compra por impulso que leva a venda de 1 para 2 peças (a meta é 1,8 peça por venda). A promoção no fundo obriga quem só quer desconto a passar por todo o preço cheio. |
| **Z7 Provadores, estoque e WC** | 17,60–23,00 | 4 provadores (P4 acessível), lounge de espera, estoque de ~10 m², acesso ao WC | Usa a hidráulica que já existe no fundo, dá privacidade e é o "ímã" do fundo (ver item 3). |

Placas de seção (acrílico ou adesivo) na altura de 2,20 m sobre cada trecho de parede: "Plus size G1–G4", "Moda modesta", "Trabalho", "Novidades". Sem placa, a cliente plus não descobre que a loja tem a grade dela.

---

## 3. Estratégia para puxar a cliente até o fundo

1. **Ponto focal no eixo da porta:** a cliente que entra pelo lado esquerdo olha direto pelo corredor esquerdo e, a 17,6 m, vê a **parede de destaque em malva (#B76E79)**: um arco pintado, o **espelho focal de 1,00 × 2,00 m** e 3 spots de 20 W. A luz mais forte do fundo atrai o olho, e o espelho faz a loja parecer maior.
2. **Promoção no fundo:** arara giratória + parede PROMO depois do caixa, com placa "Achadinhos" visível da metade da loja.
3. **Provadores bonitos e à vista:** cortinas de veludo malva, puffs e espelho externo. Quem sai do provador para se olhar no espelho grande vira propaganda para as outras clientes.
4. **Forro e luz que conduzem o olhar:** a linha contínua de 10 luminárias lineares no eixo central e os 2 trilhos paralelos criam linhas de perspectiva que "apontam" para o fundo. O piso já está pronto, por isso a condução fica a cargo do forro e da luz. Se quiser reforçar, dá para pôr uma passadeira vinílica no lounge mais tarde.
5. **Manequins em sequência:** entrada → centro (busto) → plus size. Cada um fica visível do anterior, como "degraus".
6. **Ilhas baixas (até 1,40 m):** daí qualquer ponto da loja enxerga o fundo, e o caixa enxerga a porta (segurança).
7. **Atendimento:** a vendedora recebe na Z2 e acompanha até os provadores. A regra é "toda cliente que pegou peça é convidada a provar".

---

## 4. Circulação e acessibilidade

| Trecho | Largura livre | Situação |
|---|---|---|
| Entrada (Z1) | 3,00 m | OK, sem obstáculos |
| Corredor esquerdo (parede com 0,55 m → ilhas) | ~2,00 m | **Rota acessível principal** (acima do ideal de 1,50) |
| Corredor direito | ~2,00 m | Corredor principal (acima de 1,50) |
| Ao lado da plataforma de manequins (y 3–4) | 2,00 m | OK |
| Ao lado da arara giratória (y 15) | 2,00 m à esquerda / ~1,20 m à direita (lado do caixa) | Rota pela esquerda |
| Lounge dos provadores (entre P4 e a parede PROMO) | 1,65 m | OK (≥ 1,50) |
| Hall do WC | 2,10 × ~2,00 m, com giro de Ø1,50 | OK |
| Dentro do P4 | 1,80 × 1,80 m interno, com giro de Ø1,50 | OK |

- **Ilhas centrais** com no máximo 0,96 m de largura (incluindo os cabides). Araras centrais na altura de 1,40 m (vestidos longos ficam na parede).
- **Caixa** com um trecho rebaixado de 0,90 m de largura a 0,80 m de altura, para atender cadeirante e pessoa baixa.
- **Banheiro (2,00 × 3,00 m = 6 m²):** a área é suficiente para um sanitário acessível, mas **precisa de adaptação**. Porta com pelo menos 0,80 m de vão livre (hoje ~0,70 m pelo desenho), abrindo para fora ou de correr, com puxador horizontal; barras de apoio; bacia na altura acessível; lavatório sem coluna; espelho; giro de Ø1,50 m dentro; piso antiderrapante. Custo ESTIMATIVA: R$ 1.500 a 2.500 (é obra, fica com o dono e não está no orçamento do design). **[DEPENDE DE: Agente 1]**: confirmar com a Prefeitura e os Bombeiros se o sanitário para clientes precisa ser acessível para o alvará, e conferir as medidas na NBR 9050 vigente.
- **Calçada e porta:** não há informação sobre degrau. Se houver, a rampa é obra e entra nas licenças. **[DEPENDE DE: Agente 1]**.
- **Faixa de sinalização na porta de vidro** (adesivo jateado na altura dos olhos e da cintura), para ninguém bater no vidro. Já está incluída na fachada.

---

## 5. Provadores

| Item | Especificação |
|---|---|
| Quantidade | **4**: P1, P2 e P3 comuns + P4 acessível. Com 2 a 3 vendas por hora no pico de sábado, 4 cabines evitam fila. |
| Medidas internas | P1 a P3: ~1,07 m de largura × 1,25 m de profundidade (mínimo pedido: 1,00 × 1,20). **P4: 1,80 × 1,80 m**, com abertura de 1,00 m e giro de Ø1,50 (medida usual de projeto; Agente 1 confere o item exato da NBR 9050). |
| Estrutura | **Drywall** de 2,40 m de altura, aberto em cima para o ar-condicionado circular. Custa pouco, é rápido de montar, aceita espelho e gancho com bucha própria e pode ser desmontado se o layout mudar. A parede do estoque vai até o forro. |
| Fechamento | Cortina de veludo ou linho pesado malva, com forro blackout, em trilho suíço. A cortina passa da largura do vão em 15 cm de cada lado e desce até 2 cm do piso. |
| Espelho | 0,60 × 1,70 m, 4 mm com bisotê, na parede oposta à cortina. No P4, espelho até 0,30 m do piso, para quem está sentado. |
| Gancho e banco | 3 ganchos por cabine (1,20 / 1,60 / 1,80 m de altura) + banqueta ou banco suspenso de 0,45 m de altura. No P4, banco de 0,45 × 0,70 m e gancho a 1,20 m. |
| Luz | Plafon de 18 W + perfil de LED frontal ao lado do espelho, **4.000 K, IRC ≥ 90**. Luz frontal não cria sombra no rosto nem marca a barriga; a cliente se acha bonita e compra. |
| Espera | 2 puffs de veludo rosé + **espelho externo**, que é o próprio espelho focal na face do P4 voltada para o salão. Planta natural no canto. |

---

## 6. Estoque

- **Onde:** fundo à esquerda, x de 0 a 1,90 e y de 17,60 a 23,00, ≈ **10 m²** fechados em drywall até o forro. A porta de 0,80 m com fechadura fica na parede de destaque, pintada da mesma cor para ficar discreta.
- **Capacidade:** 5 estantes de aço de 0,92 × 0,40 × 1,98 m com 6 bandejas, a ~30 peças dobradas por bandeja = ~900 peças. Some a arara de estoque de 1,50 m (~35 peças penduradas) e a bancada de recebimento e etiquetagem de 1,20 × 0,55 m. Corredor interno de ~0,85 m.
- **Quanto é preciso:** na abertura ficam ~130 peças de reserva no estoque (ver item 8). Por isso **3 estantes bastam agora**; as outras 2 entram quando o estoque total passar de ~800 peças. Com 1.000 peças no total, ficam ~400 no estoque, bem dentro da capacidade.
- **Organização:**
  1. Uma estante por grupo: (1) blusas e regatas; (2) jeans, calças, shorts e saias, com o mais pesado embaixo; (3) vestidos, conjuntos e alfaiataria; (4) plus size; (5) moda modesta, acessórios e embalagens.
  2. Dentro de cada estante: tamanho da esquerda para a direita (PP → GG; G1 → G4; 36 → 46). Cada caixa recebe uma etiqueta com categoria, tamanho, fornecedor e data de entrada.
  3. A etiqueta da prateleira usa **a mesma cor da zona do salão**. A vendedora acha a peça em 10 segundos.
  4. Prateleira de cima: sazonal, embalagens e material de vitrine. A primeira peça que entra é a primeira que vai para o salão.
  5. Caixas fixas "TROCA/DEVOLUÇÃO" e "AVARIA" na bancada.
  - **[DEPENDE DE: Agente 7]**: rotina de recebimento quinzenal e inventário.

---

## 7. Mobiliário de exposição

A lista completa, com preço novo e seminovo, fornecedor e prazo, está em `lista-mobiliario.md`. Resumo das posições:

- **Painel canaletado** (MDF branco, faixa de 0,40 a 2,20 m de altura) nas zonas mais vistas: parede esquerda de 3,0 a 9,5, parede direita de 3,0 a 8,5 e parede PROMO. **Cremalheira** dupla a cada 0,60 m no restante das paredes, também modular e bem mais barata.
- **Araras de parede:** barras retas de 1,20 m + braços frontais (face-out) que mostram o look de frente.
- **2 araras de chão duplas** de 1,20 m no eixo central (Z4 e Z5), com altura de 1,40 m.
- **2 mesas-ilha** de 1,40 × 0,80 × 0,80 m em MDF carvalho claro (Z2 novidades e Z3 jeans).
- **1 arara giratória** de 4 braços para promoção (Z6).
- **Manequins:** 4 padrão + 2 plus size + 1 busto. A vitrine tem 2 padrão + 1 plus, a entrada tem 2 padrão, o centro tem o busto e a Z5 tem 1 plus.
- **Nichos de acessórios** de 0,70 × 2,00 m junto do caixa + expositor de balcão.
- **Balcão de caixa** de 2,00 × 0,55 m, com trecho acessível, na parede direita (y 14,5–16,5). Dali a gerente vê a porta em linha reta por cima das ilhas baixas.

---

## 8. Capacidade de exposição

Regra usada: de 60% a 70% de cada parede com barra; o resto fica livre para face-out, espelho, placa e respiro. Densidade "boutique acessível" de **12 cabides por metro de barra** (10 para conjuntos). Abaixo de ~8/m a loja parece vazia; acima de ~16/m parece bazar.

| Trecho | Parede (m) | Barra útil (m) | Alturas | Peças |
|---|---|---|---|---|
| Novidades, parede esquerda | 2,5 | 1,6 | 1 | 19 + 10 face-out = 29 |
| Blusas e regatas | 4,0 | 2,6 | 2 | 62 + 10 = 72 |
| Vestidos | 3,0 | 2,0 | 1 | 24 + 10 = 34 |
| Plus size | 3,0 | 2,0 | 1,5 | 36 + 10 = 46 |
| Moda modesta | 2,0 | 1,3 | 1 | 16 + 5 = 21 |
| Novidades, parede direita | 2,5 | 1,6 | 1 | 19 + 10 = 29 |
| Jeans e calças (+ 2 prateleiras) | 3,0 | 2,0 | 1 | 24 + 20 dobradas = 44 |
| Shorts e saias | 1,5 | 1,0 | 2 | 24 |
| Conjuntos casuais | 2,0 | 1,3 | 1 | 13 + 5 = 18 |
| Alfaiataria (+ busto) | 1,8 | 1,2 | 1 | 13 |
| PROMO | 1,8 | 1,5 | 1 | 24 |
| **Paredes** | | | | **354** |
| Mesa 1 (4 pilhas × 6) + mesa 2 (6 pilhas × 6) | | | | 60 |
| 2 araras duplas (2 lados × 1,2 m × 12) | | | | 58 |
| Arara giratória | | | | 32 |
| Manequins e busto (peças vestidas) | | | | 10 |
| **Total de roupas que cabem expostas sem lotar** | | | | **≈ 510** |
| Acessórios (nichos + balcão) | | | | ~26 |

**Para as ~640 peças da abertura** (ESTIMATIVA do mix):
- Expor **~480 roupas + ~26 acessórios** (cerca de 11 por metro, uma loja "cheia e arejada").
- Guardar **~130 peças no estoque**: tamanhos repetidos e um **"lote de virada" de 15 a 20%**, peças que entram como "novidade" no dia 15, antes mesmo da primeira reposição. A loja parece nova sem gastar mais.
- Com 1.000 peças, a densidade sobe para ~14 por metro (~600 expostas) e ~400 ficam no estoque. A loja comporta isso **sem comprar móvel novo** além das 2 estantes.
- Abaixo de ~350 peças expostas a loja parece vazia. Nesse caso é melhor tirar uma arara central do que espaçar demais os cabides.

---

## 12. Conforto térmico (2 splits de 24.000 BTU/h)

**Posição** (ver `planta-iluminacao-clima.svg`):
- **AC-1:** na parede do fundo do cômodo da frente, do lado do salão (y = 3,00; x ≈ 3,4–4,5), a 2,60 m de altura, **soprando para o fundo**. Cobre de y 3 a y ~12. A condensadora vai para a laje ou a cobertura, não para a fachada (por estética).
- **AC-2:** na parede de destaque do estoque (y = 17,60; x ≈ 0,2–1,3), a 2,60 m de altura, **soprando para a frente**. Cobre de y 17 a y ~8. As linhas e o dreno passam por dentro do estoque até a parede do fundo (~6 m).
- Os dois jatos se encontram no meio. Os provadores, abertos em cima, recebem o ar que transborda.
- Um split hi-wall alcança uns 8 a 10 m. Num corredor de 23 m, um aparelho em cada ponta é a melhor distribuição sem gastar com dutos.

**A potência basta?** Cálculo simplificado de carga (ESTIMATIVA):

| Parcela | Cenário favorável | Cenário desfavorável |
|---|---|---|
| Pessoas (até 10, ~175 W cada) | 1.750 W | 1.750 W |
| Iluminação (item 9) | 1.120 W | 1.120 W |
| Equipamentos (PDV, som, frigobar) | 400 W | 400 W |
| Cobertura (129 m²) | 2.300 W (laje + telhado) | 6.400 W (telha + forro sem isolamento) |
| Vidros da fachada | 600 W (sombra) | 1.100 W (sol da tarde) |
| Porta | 1.000 W (porta de vidro com mola) | 5.000 W (porta escancarada) |
| Renovação de ar (~27 m³/h por pessoa) | 1.400 W | 1.400 W |
| **Total + 20% de margem** | **≈ 35.000 BTU/h** | **≈ 70.000 BTU/h** |

**Conclusão:** os 48.000 BTU/h **bastam se** (1) a porta ficar fechada, de vidro com mola, e não escancarada como é costume no comércio do Centro; (2) a cobertura tiver laje ou forro com isolamento; e (3) a fachada não pegar sol direto da tarde, ou receber película. Se uma dessas condições falhar, falta capacidade. A regra prática de 600 a 800 BTU/m² daria de 77.000 a 103.000 BTU/h, o que é exagerado para uma loja com LED e porta fechada, mas mostra o risco.
**Recomendações:**
- Pedir ao instalador o cálculo de carga térmica antes de comprar.
- **Deixar um ponto elétrico de reserva (220 V) no meio da loja** (y ≈ 10) para um 3º aparelho de 18.000 BTU, se for preciso.
- O teste verdadeiro é **setembro a dezembro**, os meses mais quentes. Fevereiro a abril, na quadra chuvosa, não revela o pior caso.
- **[DEPENDE DE: Agente 4]** para a compra e instalação dos splits (equipamentos) e **[DEPENDE DE: Agente 5]** para o consumo (ver `iluminacao.md`).
