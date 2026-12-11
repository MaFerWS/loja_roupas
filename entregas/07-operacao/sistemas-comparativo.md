# Agente 7: Sistema de PDV e estoque. Comparativo, recomendação e implantação

> Versão 1, de 10/12/2026. Preços **PESQUISADOS** em 10/12/2026 nas fontes citadas, que podem mudar. **Confira o preço e o plano na contratação.**
> Equipamentos e maquininha: ver `equipamentos-ti.md`.

---

## 1. O que o sistema PRECISA fazer (e por quê)

| # | Requisito | Por quê |
|---|---|---|
| 1 | **Grade de cor e tamanho** (um modelo com várias cores e tamanhos, cada um com estoque próprio) | Sem isso, a loja não sabe que acabou o **M preto** e sobrou o GG. É a base da reposição do Agente 4. |
| 2 | **NFC-e no Ceará** | **Desde 01/01/2026, a venda para pessoa física no CE é só por NFC-e; o MFE/CF-e foi encerrado** (Decreto 36.417/2025; Contábeis, consultado em 10/12/2026, PESQUISADO). Um sistema antigo, preso ao MFE, **não serve**. |
| 3 | **Etiqueta com código de barras e preço** | Agiliza o caixa e evita erro de preço. A etiqueta precisa mostrar o preço total e o parcelado (Agente 1). |
| 4 | **Relatório de giro e curva ABC por modelo**, de vendas por categoria e por vendedora | Reposição quinzenal do Agente 4 e cálculo da comissão |
| 5 | **Frente de caixa** com leitor de código de barras, várias formas de pagamento na mesma venda e troca/devolução | Uso diário |
| 6 | Integração (ou, pelo menos, conciliação fácil) com a **maquininha** | Evita digitar o valor duas vezes e ajuda a conferir o caixa |
| 7 | **App ou acesso pelo celular** | O dono vê as vendas de qualquer lugar (gestão a distância) |
| 8 | **Usuários com permissão** (a vendedora não cancela nota nem muda preço) | Controle |
| 9 | **Cadastro de clientes** com WhatsApp e autorização (LGPD) | Lista de clientes do Agente 6 |
| 10 | Preço mensal baixo, sem fidelidade e com teste grátis | O dono não conhece sistemas; precisa testar antes |
| 11 | Atualizado para a **Reforma Tributária (IBS/CBS) na NFC-e em 2027** e com **contingência off-line** da NFC-e | Evita nota rejeitada e caixa parado quando a internet cai |

---

## 2. Comparativo

| | **Bling** | **Olist ERP (antigo Tiny)** | **GestãoClick** | **Sistema de gestão Mercado Pago** |
|---|---|---|---|---|
| Preço mensal | **Cobalto R$ 55 · Mercúrio R$ 110** · Titânio R$ 185 (PESQUISADO: gosmarter.com.br, atualizado em mai/2026) | Avance R$ 59 (R$ 49 no anual) · Construa R$ 159 (R$ 119 no anual) (PESQUISADO: gosmarter.com.br, 2026) | A partir de **R$ 119** no anual; **nota fiscal só a partir do plano Prata, R$ 199/mês** (PESQUISADO: Capterra, 10/12/2026) | **R$ 79/mês**, e **grátis no mês seguinte se vender mais de R$ 10 mil** (PESQUISADO: página do Mercado Pago, 10/12/2026) |
| Teste grátis | **30 dias, sem fidelidade** (PESQUISADO: blog Bling) | [CONFIRMAR] | 10 dias, sem cartão | 2 meses (uma vez por conta) |
| Grade de cor e tamanho | Sim, por variações [CONFIRMAR na demo] | Sim, por variações [CONFIRMAR] | Sim, por variação (PESQUISADO: Capterra) | **Não informado** na página |
| NFC-e | **Sim**, na Frente de Caixa, com certificado digital + CSC (PESQUISADO: blog Bling) | Sim (citado; PDV por plano [CONFIRMAR]) | Sim (NFC-e, NF-e e NFS-e) | A página cita "Emissor de NF-e"; **NFC-e não confirmada** |
| Etiqueta com código de barras | [CONFIRMAR na demo] | [CONFIRMAR] | [CONFIRMAR] | Não informado |
| Curva ABC e giro | O blog do Bling ensina a curva ABC; relatório no sistema [CONFIRMAR] | [CONFIRMAR] | [CONFIRMAR] | "Métricas e vendas" |
| Maquininha | "Máquina POS integrada ou manual" (PESQUISADO: blog Bling); quais adquirentes [CONFIRMAR] | [CONFIRMAR] | [CONFIRMAR] | **Integração nativa com a Point Smart 2**, que tem leitor de código de barras |
| Ponto forte | Barato, muito usado no Brasil (contadores e tutoriais conhecem), começa grátis, cresce para e-commerce depois | Forte em e-commerce | Mais voltado a gestão comercial (financeiro, PDV, NF) | Mais barato e integrado à maquininha |
| Ponto fraco | Nasceu para e-commerce; frente de caixa precisa ser testada na loja | Focado em marketplace; reclamações recentes de mudança de plano e suporte no Reclame Aqui (títulos vistos em 10/12/2026) | Mais caro para ter nota fiscal; reclamação de cancelamento no Reclame Aqui | Prende a loja à maquininha do Mercado Pago, que tem **taxas publicadas mais altas** (crédito à vista a partir de 3,08%, iDinheiro, 23/11/2026); grade e NFC-e não confirmadas |

**Também vale ouvir:** uma **software house de Fortaleza** especializada em loja de moda, com suporte presencial. ESTIMATIVA: R$ 80 a R$ 200 por mês + implantação. Pergunte ao contador qual sistema os clientes dele usam no CE **com NFC-e funcionando**: é a melhor referência local.

---

## 3. Recomendação

**Bling, no plano mais barato que tenha Frente de Caixa + NFC-e + relatórios.** Referência de orçamento: **Mercúrio, R$ 110/mês** (Cobalto, R$ 55, se tiver tudo).

**Por quê:**
1. Tem tudo o que a loja precisa (grade, NFC-e, PDV, app) no preço mais baixo entre os sistemas completos.
2. **30 dias grátis, sem fidelidade:** dá para testar com peças de verdade antes de pagar.
3. É conhecido por contadores, e há muito material de ajuda em português. O dono, que vem da engenharia, aprende sozinho.
4. Se a loja abrir uma loja virtual depois, o Bling integra com as plataformas mais usadas.

**Plano B:** GestãoClick Prata (R$ 199/mês). **Plano C:** software house local.

**A decisão final só sai depois do teste de 12 itens abaixo.** Se o Bling falhar em um item marcado como **obrigatório**, passe para o plano B.

### Teste de 12 itens na demonstração ou no período grátis (11 a 15/01)
| # | Teste | Obrigatório? |
|---|---|---|
| 1 | Cadastrar 1 blusa com 3 cores × 4 tamanhos de uma vez, cada combinação com código de barras próprio | **Sim** |
| 2 | Imprimir a etiqueta (tag) com preço, "5x de R$ xx sem juros", tamanho, cor e código de barras na impressora escolhida | **Sim** |
| 3 | Dar entrada numa nota de fornecedor (XML) e o estoque subir sozinho, por cor e tamanho | **Sim** |
| 4 | Fazer uma venda com o leitor: 2 peças, pagas metade no Pix e metade no cartão em 3x | **Sim** |
| 5 | Emitir NFC-e em **homologação (teste)** no CE, com CPF na nota, e mandar a nota por WhatsApp | **Sim** |
| 6 | Fazer uma **troca**: devolver 1 peça e levar outra de preço maior, pagando a diferença | **Sim** |
| 7 | Tirar o relatório de **curva ABC por modelo** e o de **vendas por vendedora** | **Sim** |
| 8 | Ver as vendas do dia pelo **celular** | **Sim** |
| 9 | Criar o usuário "vendedora" **sem** permissão para cancelar nota, mudar preço ou dar desconto acima do Pix | **Sim** |
| 10 | Emitir NFC-e em **contingência off-line** (desligar a internet) | Desejável |
| 11 | Integrar a maquininha escolhida (o valor vai sozinho para a máquina) | Desejável |
| 12 | Confirmar que o sistema já preenche os campos de **IBS/CBS** da NFC-e para o Simples em 2027 | **Sim** (pergunte por escrito ao suporte) |

---

## 4. Padrões de cadastro (decidir antes de cadastrar a 1ª peça)

**Categorias** (iguais às do Agente 4): Blusas e regatas · Vestidos · Calças e jeans · Shorts e saias · Conjuntos casuais · Alfaiataria de entrada · Plus size · Moda modesta · Acessórios.

**Grades:**
| Grade | Tamanhos | Usada em |
|---|---|---|
| Letras | PP · P · M · G · GG | Quase tudo (grade de compra P1 M2 G2 GG1, Agente 4) |
| Plus | G1 · G2 · G3 · G4 | Plus size |
| Numérica | 36 · 38 · 40 · 42 · 44 · 46 | Jeans e calças |
| Único | U | Acessórios e peças sem tamanho |

**Cores:** lista **fechada** de nomes (cada nome com uma sigla de 3 letras), para o relatório não ter "preto", "Preto" e "PRETO" como três cores diferentes. Lista inicial: Preto (PRE) · Branco (BRA) · Off-white (OFF) · Bege (BEG) · Caramelo (CAR) · Marrom (MAR) · Vermelho (VER) · Vinho (VIN) · Rosa (ROS) · Rosa-claro (RCL) · Lilás/malva (LIL) · Azul-marinho (MAH) · Azul (AZU) · Azul-claro (ACL) · Verde (VDE) · Verde-militar (VML) · Amarelo (AMA) · Laranja/coral (LAR) · Cinza (CIN) · Jeans claro (JCL) · Jeans médio (JME) · Jeans escuro (JES) · Estampado (EST) · Listrado (LIS) · Floral (FLO) · Animal print (ANI). Cor nova só o dono ou a gerente criam.

**Código do produto (SKU):** `CATEGORIA + nº do modelo + COR + TAMANHO`
- Siglas: BL · VE · CJ (calças e jeans) · SS · CC · AL · PL · MM · AC.
- Exemplo: **VE0012-PRE-M** = vestido nº 12, preto, M.
- O nome do produto traz o fornecedor e a referência dele: "Vestido midi manga 3/4 · Destak ref. 4471". Assim a reposição sai direto do relatório.

**Código de barras:** usar o **código gerado pelo sistema**, impresso na etiqueta da loja. Se a peça de marca já tiver código de barras (GTIN/EAN) na nota do fornecedor, **copie esse código no campo GTIN** do cadastro. O contador confirma a regra de validação do GTIN na NFC-e.

**Campos fiscais (o contador define; não chute):** NCM **copiado da nota do fornecedor** (roupas ficam nos capítulos 61, de malha, e 62, de tecido plano), CFOP de venda (em geral 5102), CSOSN do Simples, origem, campos de IBS/CBS de 2027. Pedir ao contador **até 22/01** uma folha com esses códigos por categoria. [DEPENDE DE: Agente 1]

**Preço:** o preço cadastrado é o **preço do cartão em até 5x sem juros** (Agente 1). O desconto do Pix/dinheiro fica configurado na forma de pagamento [% DEPENDE DE: Agente 5]. Os preços vêm de `04-compras/precificacao.md`.

**Etiqueta (tag de 35 × 55 mm ou de tamanho parecido):**
```
[LOGO / NOME DA LOJA]
Vestido midi manga
Ref. VE0012   Cor: PRETO
TAM:  M                       ← letra grande
R$ 89,90                      ← letra grande
ou 5x de R$ 17,98 sem juros
||||||||||||||||||||||||||    ← código de barras
VE0012-PRE-M
```

---

## 5. Plano de implantação: passo a passo com datas

| # | Quando | O que fazer | Quem | Custo |
|---|---|---|---|---|
| 1 | 04 a 08/01 | Agendar demonstração do Bling, do GestãoClick e de 1 software house; pedir ao contador o nome do sistema que os clientes dele usam com NFC-e no CE | Dono | — |
| 2 | 04 a 08/01 | Pedir ao contador: CFOP, CSOSN e NCM por categoria; como credenciar a NFC-e e gerar o **CSC** na Sefaz-CE | Dono → contador | — |
| 3 | 11 a 15/01 | Fazer o **teste de 12 itens** (seção 3) no período grátis. Os testes fiscais (5 e 12) ficam para depois do CNPJ. | Dono | R$ 0 |
| 4 | 11 a 15/01 | **Comprar os equipamentos** (`equipamentos-ti.md`), junto com as compras on-line do Agente 2, para chegarem até 25/01 (as maquininhas só depois do CNPJ e da conta PJ) | Dono | ≈ R$ 8.340 (lista essencial) |
| 5 | 18/01 | **Decidir e contratar** o sistema; criar a empresa com o CNPJ (previsto para até 15/01, Agente 1) | Dono | R$ 55 a R$ 110/mês |
| 6 | 18 a 20/01 | Comprar o **certificado digital A1 (e-CNPJ)** e instalá-lo no sistema | Dono / contador | ≈ R$ 150 a R$ 250/ano (ESTIMATIVA) |
| 7 | 25 a 29/01 | Depois da **inscrição estadual (até 22/01)**, o contador credencia a NFC-e e gera o **CSC**; configurar no sistema | Contador + dono | incluso |
| 8 | 25 a 29/01 | Configurar categorias, grades, cores, fornecedores, usuários e permissões (seção 4); instalar o notebook, as impressoras e o leitor numa mesa provisória no apoio | Dono + gerente | — |
| 9 | sex 29/01 a qua 03/02 | **Cadastrar e etiquetar a Viagem 1 (237 peças)** pelo POP 3, dando entrada pela nota (XML) de cada fábrica | Gerente (dono confere) | — |
| 10 | 01 a 05/02 | Mudar o caixa para o **balcão definitivo** quando a marcenaria entregar (Agente 2); ligar a gaveta e a impressora de cupom; passar o cabo de rede | Dono + eletricista | — |
| 11 | 10 a 19/02 | Cadastrar e etiquetar as **marcas** (chegam de 10 a 19/02) e a **Viagem 2 (18/02)** | Gerente + vendedora (a partir de 15/02) | — |
| 12 | **até sex 19/02** | **Testes de NFC-e em homologação**: (a) venda de 1 peça em dinheiro; (b) 2 peças com Pix + cartão; (c) venda com CPF; (d) cancelamento; (e) troca com diferença; (f) contingência off-line. **Prazo do Agente 1: NFC-e testada até 20/02.** | Gerente + dono; contador valida | — |
| 13 | até 19/02 | Perguntar ao contador se pode fazer **1 venda real de teste** (ex.: um acessório vendido ao dono) **antes do alvará**. Se não puder, a 1ª nota real é a da inauguração, com o contador avisado e de prontidão. [DEPENDE DE: Agente 1] | Dono | — |
| 14 | sáb 20 a seg 22/02 | **Contagem completa** peça por peça × sistema (Agente 4); corrigir toda diferença antes de abrir | Gerente + vendedora + dono | — |
| 15 | 15 a 19/02 e 25/02 | **Treinamento** no sistema (dias 2 e 4 do `treinamento.md`) e **simulação** (dia 5) com vendas em modo pedido/orçamento, **sem emitir nota** | Gerente + vendedora | — |
| 16 | sex 26/02 | Zerar os pedidos de teste; conferir o estoque no sistema; separar o **fundo de troco**; carregar maquininhas, celular e notebook; fazer cópia do cadastro (exportar a planilha de produtos) | Gerente + dono | — |
| 17 | **sáb 27/02** | **Inauguração**: primeira venda real com NFC-e; o dono confere a 1ª nota no painel do sistema | Todos | — |
| 18 | seg 01/03 | O contador confere as notas do 1º dia (XML) e o fechamento do caixa | Contador | — |
| 19 | seg 01/03 e seg 15/03 | 1ª curva ABC e 1º relatório de giro (regra dos dias 1 e 15 do Agente 4) | Gerente → dono | — |

**Tempo de trabalho (ESTIMATIVA):** 648 peças ≈ 110 modelos-cor. Cadastro: ~5 min por modelo com a grade toda ≈ **9 a 10 h**. Etiquetagem: ~20 s por peça ≈ **3,5 h**. Cabe com folga entre 29/01 e 22/02.

**Risco principal:** o CNPJ (15/01) ou a inscrição estadual (22/01) atrasarem. **Plano B:** cadastrar e etiquetar tudo mesmo assim (não depende de nota fiscal) e deixar só a NFC-e para quando sair a IE. O limite para a NFC-e funcionar é **sex 26/02**. Se não funcionar, o dono **não abre** sem falar com o contador, porque vender sem nota é irregular.

---

## Fontes (consultadas em 10/12/2026)
- Migração do MFE/CF-e para a NFC-e no Ceará (Decreto 36.417/2025): https://www.contabeis.com.br/noticias/73536/ceara-encerra-mfe-e-cf-e-migracao-para-nfc-e-comeca-em-2026/
- Planos do Bling (mai/2026): https://gosmarter.com.br/bling-para-marketplace/
- Frente de Caixa e NFC-e do Bling: https://blog.bling.com.br/novo-frente-de-caixa-do-bling/
- Planos do Olist ERP/Tiny: https://gosmarter.com.br/tiny-erp-para-e-commerce/
- GestãoClick (preço e recursos): https://www.capterra.com/p/207022/GestaoClick/
- Sistema de gestão do Mercado Pago: https://www.mercadopago.com.br/ferramentas-para-vender/sistema-de-gestao
