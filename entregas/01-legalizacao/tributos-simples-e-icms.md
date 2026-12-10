# Agente 1: Tributos. Simples Nacional, CNAEs e ICMS de entrada no Ceará

> Versão de 10/12/2026. Legenda: PESQUISADO (fonte e data) · ESTIMATIVA · [PREMISSA].
> Este arquivo cobre as tarefas 2, 3 e 4.

---

## 1. Regime tributário: Simples Nacional, Anexo I (comércio)

**Confirmado: ME (microempresa) optante pelo Simples Nacional, Anexo I.**
- O Anexo I é o de **comércio**. A loja paga todos os tributos federais, o ICMS e (a partir de 2027) a CBS e o IBS numa **única guia mensal, o DAS**, calculada sobre o faturamento do mês.
- A ME vai até R$ 360 mil de faturamento por ano. Acima disso, a empresa passa a ser EPP (até R$ 4,8 milhões), **continua no Simples** e só muda de faixa. O contador cuida desse enquadramento.
- Vantagem importante para quem contrata CLT: no Anexo I, a **contribuição patronal ao INSS (20% da folha) já está dentro do DAS**. Na folha, a loja paga só FGTS, 13º, férias e os demais direitos (ver `contratacao-clt.md`).

### Reforma tributária: o que muda em 2027 (PESQUISADO, Agência Gov/Receita Federal, 01/09/2026)
- A partir de 2027, a **CBS** (federal) substitui o PIS e a Cofins, e o **IBS** começa em fase de teste. Para a empresa no **Simples "puro"**, os dois são pagos **dentro do próprio DAS**, sem guia nova.
- Existe a opção "híbrida" (pagar CBS e IBS fora do Simples para gerar crédito a clientes empresas). **Ela não interessa a uma loja que vende para o consumidor final.** Recomendação: **Simples puro** (é o padrão, sem fazer nada).
- Para empresa nova, a opção pelo Simples feita na abertura vale para o ano. Confirmar com o contador se a regra de opção para empresas abertas em 2027 mudou com a reforma.
- A NFC-e passa a ter campos de CBS e IBS: o sistema de vendas precisa estar atualizado para 2027. [DEPENDE DE: Agente 7]

### Por que o MEI não serve
| Motivo | Detalhe |
|---|---|
| **Faturamento** | O limite do MEI é **R$ 81 mil por ano** (PESQUISADO: regra em vigor; o PLP 186/2026, aprovado na Câmara em 14/10/2026, propõe R$ 110 mil em 2027 e R$ 140 mil em 2028, mas **ainda depende do Senado e da sanção**; LegisWeb, 15/10/2026). Mesmo o cenário pessimista da loja (cerca de R$ 207 mil por ano) é mais que o dobro do limite. |
| **Empregados** | O MEI pode ter **1 empregado** (o projeto propõe 2). A loja abre com **2 CLT** (gerente + vendedora). |
| **Risco de desenquadramento** | Quem passa mais de 20% do limite é desenquadrado com efeito retroativo a janeiro e paga a diferença de impostos com juros. Começar como MEI seria trocar de regime no meio do caminho, com custo e retrabalho. |

---

## 2. CNAEs

| Tipo | CNAE | Descrição | Por quê |
|---|---|---|---|
| **Principal** | **4781-4/00** | Comércio varejista de artigos do vestuário e acessórios | Atividade central: roupas e acessórios do vestuário (cintos, lenços, chapéus etc.). Está no nível de **risco I (baixo risco)** da Res. CGSIM 51/2019 (PESQUISADO, buscadorncm.com.br, 10/12/2026). |
| Secundário | 4782-2/01 | Comércio varejista de calçados | Permite vender sandálias e rasteiras como complemento do look, se o Agente 4 decidir. Não custa nada incluir agora. |
| Secundário | 4782-2/02 | Comércio varejista de artigos de viagem | Cobre **bolsas** e mochilas. O contador confirma se as bolsas já cabem no 4781-4/00. |
| Secundário | 4789-0/01 | Comércio varejista de suvenires, bijuterias e artesanatos | **Bijuterias** (brincos, colares), item de alto markup e venda por impulso no caixa. Também cobre suvenires religiosos e de romaria, se um dia fizer sentido perto do Santuário. |

**O que NÃO incluir sem falar com o contador:**
- **Cosméticos e perfumaria (4772-5/00):** em geral têm ICMS por substituição tributária e regras próprias. Só inclua se for vender.
- **Ajustes e costura cobrados à parte:** isso é serviço, que paga ISS e cai em outro anexo do Simples. Se a loja fizer barra de calça de graça, como cortesia, não precisa de CNAE.
- **Moda íntima** já saiu do mix (decisão do dono de 10/12/2026), então não há CNAE extra.

Todo CNAE incluído precisa ser **aprovado na consulta de viabilidade** da prefeitura para o endereço. Por isso a lista deve ser fechada **antes** da etapa 1 do checklist.

---

## 3. Alíquota efetiva do Simples nos 3 cenários

### Tabela do Anexo I (comércio). PESQUISADO: LC 123/2006, Anexo I, na redação da LC 155/2016, em vigor
| Faixa | Receita bruta em 12 meses (RBT12) | Alíquota nominal | Parcela a deduzir |
|---|---|---|---|
| 1ª | até R$ 180.000,00 | 4,00% | R$ 0 |
| 2ª | de R$ 180.000,01 a R$ 360.000,00 | 7,30% | R$ 5.940,00 |
| 3ª | de R$ 360.000,01 a R$ 720.000,00 | 9,50% | R$ 13.860,00 |
| 4ª | de R$ 720.000,01 a R$ 1.800.000,00 | 10,70% | R$ 22.500,00 |
| 5ª | de R$ 1.800.000,01 a R$ 3.600.000,00 | 14,30% | R$ 87.300,00 |
| 6ª | de R$ 3.600.000,01 a R$ 4.800.000,00 | 19,00% | R$ 378.000,00 |

### Fórmula
**Alíquota efetiva = (RBT12 × alíquota nominal − parcela a deduzir) ÷ RBT12**
**DAS do mês = faturamento do mês × alíquota efetiva**

### Premissas do cálculo (ESTIMATIVA)
- Vendas por dia, dos cenários do contexto comum: 4 (pessimista), 7 (realista) e 11 (otimista).
- Ticket médio: R$ 166 (contexto comum).
- **26 dias de loja aberta por mês** (segunda a sábado). [PREMISSA] Média anual, sem sazonalidade.
- Faturamento anual = vendas por dia × R$ 166 × 26 × 12.

| Cenário | Faturamento por mês | Faturamento anual (RBT12) | Faixa | Conta | **Alíquota efetiva** | **DAS por mês** |
|---|---|---|---|---|---|---|
| Pessimista (4 vendas/dia) | R$ 17.264 | R$ 207.168 | 2ª | (207.168 × 7,30% − 5.940) ÷ 207.168 = 9.183,26 ÷ 207.168 | **4,43%** | **≈ R$ 765** |
| Realista (7 vendas/dia) | R$ 30.212 | R$ 362.544 | 3ª | (362.544 × 9,50% − 13.860) ÷ 362.544 = 20.581,68 ÷ 362.544 | **5,68%** | **≈ R$ 1.715** |
| Otimista (11 vendas/dia) | R$ 47.476 | R$ 569.712 | 3ª | (569.712 × 9,50% − 13.860) ÷ 569.712 = 40.262,64 ÷ 569.712 | **7,07%** | **≈ R$ 3.355** |

**Atenção, Agente 5:** o plano de referência usou de 4% a 5,3%. **No cenário realista, use cerca de 5,7%. No otimista, cerca de 7,1%.** A alíquota sobe junto com o faturamento, porque a empresa muda de faixa. [DEPENDE DE: Agente 5]

### Como fica no primeiro ano (empresa nova)
- No 1º mês de atividade, o RBT12 é o faturamento do próprio mês × 12. Do 2º ao 11º mês, é a **média dos meses anteriores × 12** (LC 123/2006, art. 18, §§ 2º e 3º; PESQUISADO, texto da lei).
- Como o CNPJ deve sair em janeiro e a loja só vende a partir de 27/02, os meses sem venda entram na média e **puxam a alíquota para baixo nos primeiros meses**. Confirme com o contador como os meses sem faturamento entram no cálculo. A diferença é pequena e favorável.
- Exemplo: em março de 2027, no cenário realista, a média de janeiro (R$ 0) e fevereiro (1 dia de venda) é baixa. O DAS de março provavelmente sai na **1ª faixa (4%)**. Daí em diante, a alíquota converge para cerca de 5,7%.

---

## 4. ICMS nas compras de fora do Ceará (marcas de SC e SP)

### 4.1 O que se aplica e o que não se aplica

| Mecanismo | Vale para esta loja? | Explicação |
|---|---|---|
| **Substituição tributária (carga líquida) do setor de confecções** (Decreto CE 34.256/2021, com percentuais atualizados pelo Decreto 35.957/2024) | **NÃO.** | Esse regime vale para atacadistas e varejistas de vestuário (incluindo o CNAE 4781-4/00), mas **exclui expressamente as empresas do Simples Nacional** (CRC-CE, resumo do Decreto 34.256/2021, consultado em 10/12/2026; PESQUISADO). Para referência, o varejista fora do Simples paga até 15,60% nas compras com etapa no Sul ou no Sudeste (Sintaf-CE, 19/04/2024). Isso **não** se aplica à loja enquanto ela estiver no Simples. |
| **ICMS antecipado / diferencial de alíquotas na entrada** (antecipação **sem** encerramento da tributação) | **SIM, provavelmente.** | A LC 123/2006, art. 13, § 1º, XIII, "g", item 2, permite que o estado cobre da empresa do Simples, na compra interestadual para revenda, **a diferença entre a alíquota interna e a interestadual**. O STF confirmou que essa cobrança é constitucional (RE 970.821, Tema 517, 2021). O RICMS-CE prevê o "ICMS Antecipado" na entrada de mercadoria no estado (Decreto 33.327/2019, art. 3º, IX, e art. 25, XI: base = valor da operação + IPI + frete + seguro + encargos). **Não consegui confirmar no texto vigente o artigo e o método de cálculo exatos para o Simples. É a pergunta nº 1 para o contador e para a Sefaz-CE.** |
| **DIFAL de consumidor final** | Não | Só vale para compras de uso e consumo ou de ativo imobilizado (por exemplo, araras e manequins comprados de fora). Nesses casos pode haver DIFAL, e o contador orienta. |

**Por que isso importa:** na empresa do Simples, esse ICMS antecipado **não gera crédito** e **não reduz o DAS**, porque a venda continua tributada normalmente na guia. Ou seja, **ele vira custo da mercadoria**.

### 4.2 Quanto isso soma ao custo (ESTIMATIVA)

Dados:
- **Alíquota interna do Ceará: 20%** (modal desde 2024; PESQUISADO: Sintaf-CE, notícia de 19/04/2024, "alíquota modal subiu de 18% para 20%").
- **Alíquota interestadual de SC e SP para o CE: 7%** (regra do Senado: Sul/Sudeste, exceto ES, para o Nordeste). De Goiás, do Centro-Oeste ou de outro estado do Nordeste para o CE, a alíquota é **12%**.

Há duas formas de cálculo, e o contador confirma qual o Ceará usa:

| Método | Fórmula | Acréscimo sobre o valor da nota (SC/SP) | Acréscimo (GO e outros com 12%) |
|---|---|---|---|
| Base simples | valor × (20% − 7%) | **13,0%** | 8,0% |
| Base "por dentro" (base dupla) | [(valor − ICMS de origem) ÷ (1 − 20%)] × 20% − ICMS de origem | **16,25%** | 10,0% |

**Exemplo:** uma calça jeans comprada em SC por R$ 62 custa à loja **R$ 70,06 a R$ 72,08** só com o ICMS antecipado, **antes do frete** (de 4% a 8% para as marcas do Sul).

**Impacto no estoque inicial (ESTIMATIVA):** R$ 25.000 × 55% de marcas do Sul = R$ 13.750, e 13% a 16,25% disso dá **R$ 1.790 a R$ 2.235 de ICMS a pagar na entrada**. No custo médio de todo o estoque, isso equivale a **+7% a +9%** se 55% vier de SC ou SP.

**Consequências práticas para os Agentes 4 e 5:**
- **Fortaleza fica mais barata em imposto.** Compras dentro do Ceará não têm antecipação para a empresa do Simples (é operação interna). Isso reforça o peso de Fortaleza no mix. [DEPENDE DE: Agente 4]
- **Atenção à nota fiscal nas compras em polos (José Avelino, Centro Fashion, Maraponga etc.).** **Toda compra precisa de nota fiscal no CNPJ da loja.** Mercadoria sem nota pode ser apreendida e gera multa. Além disso, sem nota de entrada, o faturamento da loja fica sem custo comprovado.
- **Fluxo de caixa:** se a loja não for **credenciada** na Sefaz-CE para pagar até o dia 20 do mês seguinte, o ICMS antecipado é cobrado **na entrada da mercadoria no estado** (posto fiscal), ou a transportadora paga e repassa a cobrança. A mercadoria pode ficar retida até o pagamento (RICMS-CE, art. 88, incisos VIII e IX; PESQUISADO na versão original do decreto, a confirmar na vigente). O ICMS antecipado **não pode ser parcelado** (art. 94, § 3º, II). O Agente 5 deve prever esse desembolso **no mês da compra**. [DEPENDE DE: Agente 5]
- O Agente 5 deve usar o **custo da peça do Sul + 13% a 16,25% de ICMS + 4% a 8% de frete** na formação do preço.

### 4.3 O que perguntar, exatamente, à Sefaz-CE e ao contador
1. "Uma ME **optante pelo Simples Nacional**, CNAE 4781-4/00, que compra **roupas para revenda de fornecedores de SC e SP**, paga ICMS Antecipado na entrada? Com base em qual artigo do RICMS-CE (Decreto 33.327/2019)?"
2. "O cálculo é com base simples (20% − 7%) ou com base dupla/por dentro? Há carga líquida ou percentual específico para o Simples?"
3. "Se o fornecedor de SC for **também do Simples** e a nota não tiver destaque de ICMS, qual é o crédito considerado: 7% ou nenhum?"
4. "Como a loja se **credencia** para pagar até o dia 20 do mês seguinte, em vez de pagar no posto fiscal? Empresa nova pode se credenciar? Quais são as exigências?"
5. "Compras dentro do Ceará (fábricas de Fortaleza) têm alguma antecipação ou ST para empresa do Simples?"
6. "Há incidência de **FECOP** (adicional de 2%) sobre vestuário?" (em geral o FECOP recai sobre itens supérfluos; confirmar)
7. "A empresa do Simples no Ceará precisa entregar a **DeSTDA** e/ou alguma escrituração estadual (EFD)?"

Canais: o **contador** (primeira opção) ou o **atendimento da Sefaz-CE** (portal e Célula de Atendimento; há unidade regional que atende o Sertão Central/Canindé, a confirmar).

---

## Fontes consultadas em 10/12/2026
- CRC-CE, resumo do Decreto 34.256/2021 (ST de vestuário; exclui o Simples): https://www.crc-ce.org.br/crcnovo/files/28092021.pdf
- Sintaf-CE, "Após pressão, Governo reduz alíquota…" (19/04/2024): https://www.sintafce.org.br/apos-pressao-governo-reduz-aliquota-e-setor-preve-roupas-mais-baratas-no-ceara/
- RICMS-CE, Decreto 33.327/2019 (versão original): https://www.sefaz.ce.gov.br/wp-content/uploads/sites/61/2020/01/Decreto-n%C2%BA-33.327-de-2019.pdf
- Fórum Contábeis, ICMS antecipado no Ceará para o Simples (2017, desatualizado; serviu só de pista): https://www.contabeis.com.br/forum/tributos-estaduais-municipais/269323/icms-antecipado-no-estado-do-ceara/
- Agência Gov, opção pelo Simples e CBS/IBS em 2027 (01/09/2026): https://agenciagov.ebc.com.br/noticias/202609/receita-federal-alerta-comeca-hoje-o-prazo-para-opcao-pelo-simples-nacional-e-para-a-escolha-do-modelo-de-recolhimento-do-ibs-e-da-cbs-em-2027-1
- LegisWeb, Câmara aprova aumento do teto do MEI (15/10/2026): https://www.legisweb.com.br/noticia/?id=34560
- LC 123/2006 (Anexo I, arts. 13 e 18): texto da lei.
