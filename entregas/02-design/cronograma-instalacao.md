# Agente 2 · Design: cronograma de compra e instalação

> Versão 1, de 10/12/2026. O plano começa em 04/01/2027.
> **Data-limite: sexta, 19/02/2027.** Até essa data, móveis, luz, fachada e provadores precisam estar prontos. De 20 a 26/02 a loja é só mercadoria e arrumação. Inauguração no sábado, 27/02.
> Prazos de entrega até Canindé = ESTIMATIVA. Confirmar no pedido.
> Riscos de calendário:
> - Marcenarias e comunicação visual voltam devagar das férias de fim de ano (primeira semana de janeiro).
> - **Carnaval de 06 a 10/02**: não conte com entrega nem com mão de obra nesses dias.
> - Dia do Romeiro (03/02): a cidade fica cheia, o que é bom para divulgar e ruim para trânsito e frete.

## Linha do tempo

| Quando | O que | Quem executa | Depende de | Custo no período (Recom.) |
|---|---|---|---|---|
| **04 a 08/01** | Medir na obra: pé-direito, tipo de forro, porta, pilastra, porta do WC, pontos elétricos. Atualizar a planta (rodar `gerar-plantas.py`). | Dono (+ Agente 2, se for preciso refazer) | Respostas às perguntas | — |
| 04 a 08/01 | **Engenheiro avalia o vão da vitrine e a porta do WC** (ART) | Dono + engenheiro | — | fora do design |
| 04 a 08/01 | Pedir 3 orçamentos: marceneiro, drywall, comunicação visual (ACM), eletricista, vidraçaria | Dono | Esta lista | — |
| **até 12/01 (ter)** | **Fechar o marceneiro** (canaletado, mesas, nichos, balcão, tablado) com entrega até 05/02. Sinal de 50%. | Dono | Medidas conferidas | 4.635 |
| 11 a 15/01 | Compras on-line: trilhos, spots, luminárias, timer, cremalheira, barras, puffs, cabides, estantes e caixas. Chegada até 29/01. | Dono / Agente 4 | — | 9.480 |
| **até 15/01** | **Aprovar a arte da fachada** e fechar o ACM, a bandeira e os adesivos (sinal de 50%) | Dono + **Agente 6** (logo) | Nome e logo prontos | 1.725 |
| 18 a 29/01 | Obra do vão da vitrine e alargamento da porta do WC | Dono (pedreiro + engenheiro) | Liberação do engenheiro | fora do design |
| 19 a 23/01 | Drywall do estoque (até o forro) e dos provadores (2,40 m) + porta do estoque | Equipe de drywall | Medidas | 4.840 |
| 21 a 28/01 | Eletricista passa os circuitos C1 a C8 (trilhos, vitrine e fachada, splits, reserva, caixa) | Eletricista (obra) | Planta de iluminação | (na obra) |
| 26 a 30/01 | Pintura de destaque (malva, arco, provadores, caixa) | Pintor | Drywall com massa seca | 900 |
| 29/01 | Vidraçaria mede o vão da vitrine e os espelhos | Vidraçaria | Vão pronto | — |
| **01 a 05/02** | Instalar os splits (AC-1 e AC-2) | Instalador (**Agente 4** compra) | Pontos de 220 V e dreno | (Agente 4) |
| 02 a 04/02 | Montar trilhos, spots, luminárias e timer | Eletricista | Material entregue | 1.000 |
| 02 a 05/02 | **Marceneiro entrega e monta** canaletado, mesas, nichos, balcão e tablado. Pagar o saldo. | Marceneiro | Pintura pronta | 4.635 |
| 03 a 05/02 | Instalar cremalheiras e barras | Marceneiro ou faz-tudo | Paredes pintadas | (já pago) |
| **03/02** | Vidro coberto com adesivo "Inauguração 27/02" (Dia do Romeiro) | Gráfica / **Agente 6** | Arte | (no F3) |
| 06 a 10/02 | **Carnaval: pausa** | — | — | — |
| 11 a 12/02 | Vidro da vitrine (temperado ou laminado) | Vidraçaria | Medição de 29/01 | fora do design |
| 11 a 13/02 | Instalar a testeira ACM, a bandeira, as arandelas e os adesivos da porta. Pagar o saldo. | Comunicação visual + eletricista | Licença ([DEPENDE DE: Agente 1]) | 2.375 |
| 11 a 13/02 | Viagem a Fortaleza: manequins, araras seminovas, giratória (junto com a compra de mercadoria do Agente 4) | Dono | — | 3.400 |
| 15 a 18/02 | Provadores: espelhos, cortinas, bancos e ganchos; espelho focal; puffs; plantas; placas de seção; montar as estantes do estoque | Vidraçaria, costureira, dono | Drywall e pintura prontos | 3.100 |
| 18/02 | Mirar os spots (com uma arara de teste), programar o timer, testar os splits com a porta fechada | Eletricista + dono | Tudo instalado | — |
| **19/02 (sex)** | **VISTORIA FINAL**: checklist abaixo. O que faltar vira prioridade de 20 a 22/02. | Dono + gerente | — | frete e sobras: 500 |
| 20 a 25/02 | Receber, conferir e etiquetar a mercadoria; abastecer o estoque | Gerente + vendedora ([DEPENDE DE: Agentes 4 e 7]) | Mercadoria | — |
| 24 a 26/02 | Montagem visual pelo `guia-vitrinismo.md`: paredes, mesas, manequins | Gerente + vendedora + dono | Mercadoria etiquetada | — |
| **26/02, à noite** | Tirar a cobertura e acender a vitrine V1 | Gerente | — | — |
| **27/02 (sáb)** | **Inauguração** | Todos | — | — |

**Desembolso do design:**

| Período | Valor |
|---|---|
| Até 15/01 | ≈ R$ 15.840 |
| 16 a 31/01 | ≈ R$ 5.740 |
| Fevereiro | ≈ R$ 15.010 |
| **Total** | **R$ 36.590** (versão recomendada) |

**[DEPENDE DE: Agente 5]**: fluxo de caixa.

## Checklist da vistoria de 19/02

- [ ] Corredores com ≥ 1,50 m livres em toda a profundidade; rota até o WC e o P4 sem obstáculo; giro de Ø1,50 no P4 e no hall do WC.
- [ ] Balcão de caixa com trecho de 0,80 m de altura; da posição da gerente, ela vê a porta.
- [ ] Todos os spots acesos e mirados; timer da vitrine e da fachada testado (liga às 17h30, desliga às 22h).
- [ ] Provadores: espelho firme, 3 ganchos, banco, cortina fechando sem fresta, luz frontal acesa.
- [ ] Estoque fechado a chave; estantes etiquetadas com as cores das zonas.
- [ ] Testeira acesa; adesivos da porta colados; faixa de segurança no vidro.
- [ ] Splits gelando com a porta fechada; dreno sem pingar.
- [ ] Apoio da equipe com armário com chave e espaço de lanche.

## O que pode ficar para depois da inauguração sem prejudicar as vendas

| Item | Quando | Custo (ESTIMATIVA) | Por que pode esperar |
|---|---|---|---|
| 2 estantes extras de estoque | Quando o estoque passar de ~800 peças | 600 (seminovas) | Na abertura o estoque guarda só ~130 peças. |
| Letreiro de neon da parede focal | Antes do Dia das Mães (até 25/04) | 450 | O espelho + o malva + a luz já fazem o ponto focal. O neon é o reforço de Instagram. |
| Mesas-ninho complementares (2 mesas baixas de 1,00 × 0,60 × 0,65 encaixadas nas mesas-ilha) | Março | 1.000 | Aumenta a área de dobrados quando o estoque crescer. |
| Película de controle solar e toldo | Depois de observar o sol por 2 semanas | 750 a 1.650 | Só se a fachada esquentar ou refletir. |
| 3º split de 18.000 BTU no ponto de reserva | Antes de setembro, se a loja passar de ~26 °C com a porta fechada | (Agente 4) | O teste real é no 2º semestre, mais quente. |
| Vidro lateral da vitrine voltado para a entrada (parede x = 3,00; y 0–1,2) | Ano 1 | ~1.200 + engenheiro | Bonito, mas não muda a decisão de entrar. |
| Passadeira vinílica no lounge | Ano 1 | 300 | Estética. |
| Trocar manequins seminovos por novos padronizados | Ano 1 | ~1.200 | Só se os seminovos destoarem. |
| Ventilador de parede no lounge dos provadores | Se as clientes reclamarem de calor | 200 | Depende do teste com os splits. |
