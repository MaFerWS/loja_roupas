# -*- coding: utf-8 -*-
"""Gera a planilha do plano financeiro (Agente 5, FECHAMENTO / 2a rodada, 11/12/2026) com formulas reais.
Uso: python3 gera_plano_financeiro.py plano-financeiro-final.xlsx
A versao da 1a rodada esta em gera_plano_financeiro_rodada1.py."""
import datetime as dt
import sys
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = sys.argv[1]

YEL = PatternFill('solid', fgColor='FFF2A8')
BLUE = PatternFill('solid', fgColor='DDEBF7')
HDR = PatternFill('solid', fgColor='1F4E78')
SUB = PatternFill('solid', fgColor='D9E1F2')
TOT = PatternFill('solid', fgColor='E2EFDA')
RED = PatternFill('solid', fgColor='F8CBAD')
ORA = PatternFill('solid', fgColor='FFE699')
WF = Font(color='FFFFFF', bold=True)
B = Font(bold=True)
TITLE = Font(bold=True, size=14, color='1F4E78')
NOTE = Font(italic=True, color='595959', size=9)
thin = Side(style='thin', color='BFBFBF')
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
RS = '"R$" #,##0;[Red]-"R$" #,##0'
RS2 = '"R$" #,##0.00;[Red]-"R$" #,##0.00'
PCT = '0.0%'
PCT2 = '0.00%'
DT = 'dd/mm/yyyy'
DTS = 'dd/mm'
MES = 'mmm/yy'
NUM1 = '0.0'
NUM2 = '0.00'
INT = '#,##0'

wb = Workbook()


def name(n, ref):
    wb.defined_names[n] = DefinedName(n, attr_text=ref)


def q(ws):
    return "'" + ws.title + "'"


def put(ws, cell, v, fmt=None, fill=None, font=None, wrap=False, border=True):
    c = ws[cell]
    c.value = v
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if font:
        c.font = font
    if wrap:
        c.alignment = Alignment(wrap_text=True, vertical='top')
    if border:
        c.border = BOX
    return c


def header(ws, row, labels, col=1):
    for i, t in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=t)
        c.fill = HDR
        c.font = WF
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
        c.border = BOX


def title(ws, text, sub=None):
    ws['A1'] = text
    ws['A1'].font = TITLE
    if sub:
        ws['A2'] = sub
        ws['A2'].font = NOTE


# ---------------------------------------------------------------- LEIA-ME
ws0 = wb.active
ws0.title = 'LEIA-ME'

# ---------------------------------------------------------------- PREMISSAS
wp = wb.create_sheet('Premissas')
title(wp, 'PREMISSAS — tudo o que a planilha usa está aqui (células AMARELAS podem ser mudadas)',
      'Agente 5 · FECHAMENTO (2ª rodada) · 11/12/2026, com os resumos dos Agentes 1, 2, 4, 6 e 7 e as respostas do dono. ESTIMATIVA = premissa a confirmar; PESQUISADO = fonte e data; [PREMISSA] = suposição prudente do Agente 5. Mude só o amarelo.')
header(wp, 4, ['Premissa', 'Valor', 'Unidade', 'Tipo', 'Fonte / observação'])
wp.column_dimensions['A'].width = 58
wp.column_dimensions['B'].width = 16
wp.column_dimensions['C'].width = 14
wp.column_dimensions['D'].width = 16
wp.column_dimensions['E'].width = 95

D = dt.date
P = [
    ('sec', '1. Calendário'),
    ('DataInicio', 'Início do plano (dia 1, segunda-feira)', D(2027, 1, 4), DT, 'data', 'DONO', 'respostas-do-dono.md, 10/12/2026'),
    ('DataAbertura', 'Inauguração = 1º dia de vendas (sábado)', D(2027, 2, 27), DT, 'data', 'DONO', 'respostas-do-dono.md, 10/12/2026'),
    ('DataFim90', 'Fim dos 90 dias (dia 90)', D(2027, 4, 3), DT, 'data', 'DONO', 'contexto-comum.md'),
    ('DiasSemana', 'Dias de loja aberta por semana (seg a sáb)', 6, INT, 'dias', 'DONO', 'Seg–sex 8h–17h; sáb 8h–14h. Domingo fechado. Feriados da lista abaixo: fechado.'),
    ('FatorInauguracao', 'Multiplicador de vendas do dia da inauguração', 3, NUM1, 'x', 'ESTIMATIVA', 'Agente 6 (resumo 06, item 5): sugere fator 3 no dia (meta da equipe: 30 vendas). Com 3, o realista dá ~11 vendas no dia, bem abaixo da meta de 30: prudente.'),
    ('sec', '2. Vendas (cenários = loja já madura, mês "normal", sem sazonalidade e sem rampa)'),
    ('VendasPess', 'Cenário PESSIMISTA — vendas (atendimentos com compra) por dia', 4, NUM1, 'vendas/dia', 'ESTIMATIVA', 'Plano de referência (nov/2026)'),
    ('VendasReal', 'Cenário REALISTA — vendas por dia', 7, NUM1, 'vendas/dia', 'ESTIMATIVA', 'Plano de referência (nov/2026)'),
    ('VendasOtim', 'Cenário OTIMISTA — vendas por dia', 11, NUM1, 'vendas/dia', 'ESTIMATIVA', 'Plano de referência (nov/2026)'),
    ('PrecoMedio', 'Preço médio de etiqueta por peça', 97.05, RS2, 'R$/peça', 'ESTIMATIVA', 'Agente 4 (resumo 04, item 1): 648 peças valem R$ 62.890 na etiqueta = R$ 97,05/peça. Rodada 1: R$ 92,40.'),
    ('CustoPeca', 'Custo médio por peça (preço do fornecedor, sem frete nem ICMS)', 37.67, RS2, 'R$/peça', 'ESTIMATIVA', 'Agente 4 (resumo 04, item 1): R$ 24.412 ÷ 648 peças = R$ 37,67 no atacado. Rodada 1: R$ 39,16.'),
    ('PecasVenda', 'Peças por venda (PA)', 1.8, NUM2, 'peças', 'ESTIMATIVA', 'contexto-comum; meta do Agente 7 (≥ 1,8)'),
    ('Desconto', 'Desconto médio concedido sobre o preço de etiqueta', 0.08, PCT, '%', 'ESTIMATIVA', 'Mantido (prudente). Soma: desconto Pix/dinheiro (5% × 25% das vendas ≈ 1,3%), cartão fidelidade do Agente 6 (~5% para as clientes fiéis), vale de aniversário e, a partir de 28/04, liquidação de peça parada (Agente 4).'),
    ('TicketCheio', 'Ticket médio a preço de etiqueta (calculado)', '=PrecoMedio*PecasVenda', RS2, 'R$/venda', 'CÁLCULO', 'preço médio × peças por venda'),
    ('TicketLiq', 'Ticket médio que realmente entra (após desconto) (calculado)', '=TicketCheio*(1-Desconto)', RS2, 'R$/venda', 'CÁLCULO', 'ticket de etiqueta × (1 − desconto)'),
    ('EstoqueInicial', 'Estoque inicial a custo (preço do fornecedor)', 25000, RS, 'R$', 'DONO', 'respostas-do-dono.md: ~R$ 25 mil. Agente 4: 648 peças, R$ 24.412 + R$ 588 de verba de ajuste.'),
    ('AreaVendas', 'Área de vendas', 129, INT, 'm²', 'DONO', 'Planta do dono (contexto-comum)'),
    ('sec', '3. Formas de pagamento, taxas e prazos de recebimento'),
    ('PctDinheiro', 'Vendas em dinheiro', 0.05, PCT, '% das vendas', 'ESTIMATIVA', 'Agente 7 (equipamentos-ti.md, seção 4): 5%. Conferir após 4 semanas com o fechamento diário.'),
    ('TaxaDinheiro', 'Custo do dinheiro', 0, PCT2, '%', 'ESTIMATIVA', 'Sem taxa (mas tem risco de diferença de caixa)'),
    ('PctPix', 'Vendas em Pix', 0.20, PCT, '% das vendas', 'ESTIMATIVA', 'Agente 7: 20%'),
    ('TaxaPix', 'Taxa do Pix recebido', 0, PCT2, '%', 'PESQUISADO', 'Agente 7 (iDinheiro, 23/11/2026): Pix 0% na InfinitePay, Ton, Stone, SumUp e Cielo; 0,35%–0,49% no PagBank e no Mercado Pago.'),
    ('PctDebito', 'Vendas no débito', 0.15, PCT, '% das vendas', 'ESTIMATIVA', 'Agente 7: 15%'),
    ('TaxaDebito', 'Taxa do débito', 0.0119, PCT2, '%', 'PESQUISADO', 'Ton T3: 1,19% (iDinheiro, 23/11/2026, via Agente 7). Faixa publicada: 0,74% a 1,25%.'),
    ('PrazoDebito', 'Prazo para o débito cair na conta', 1, INT, 'dias', 'ESTIMATIVA', 'D+1 é o padrão de mercado'),
    ('PctCredVista', 'Vendas no crédito à vista (1x)', 0.25, PCT, '% das vendas', 'ESTIMATIVA', 'Agente 7 usou 20% à vista e 40% parcelado; mantive os 35% de parcelado do pedido e pus os 5 pontos no à vista.'),
    ('TaxaCredVista', 'Taxa do crédito à vista', 0.0285, PCT2, '%', 'PESQUISADO', 'Ton T3: 2,85% (iDinheiro, 23/11/2026, via Agente 7). Faixa publicada: 2,69% a 3,45%.'),
    ('PrazoCredVista', 'Prazo para o crédito à vista cair na conta (sem antecipar)', 30, INT, 'dias', 'ESTIMATIVA', 'D+30 é o padrão sem antecipação'),
    ('PctParcelado', 'Vendas no crédito parcelado (2x a 5x)', 0.35, PCT, '% das vendas', 'ESTIMATIVA', 'contexto-comum e pedido ao Agente 5: 35%'),
    ('TaxaParcelado', 'Taxa do crédito parcelado (2x a 5x)', 0.0499, PCT2, '%', 'PESQUISADO', 'Ton 2x–6x: 4,99% (Calculadora Brasil, taxas de jun/2026, via Agente 7). As outras empresas não publicam: pedir na proposta.'),
    ('NParcelas', 'Número médio de parcelas (1 a 5)', 4, INT, 'parcelas', 'ESTIMATIVA', 'Público paga em 3x a 5x (contexto-comum)'),
    ('DiasParcela', 'Dias entre uma parcela e outra', 30, INT, 'dias', 'ESTIMATIVA', '1ª parcela em D+30, 2ª em D+60...'),
    ('Antecipar', 'Antecipar o parcelado? (0 = não, 1 = sim)', 0, INT, '0 ou 1', 'DECISÃO', 'Padrão: NÃO antecipar. Mude para 1 para ver o efeito no caixa e no lucro.'),
    ('TaxaAntecipMes', 'Taxa de antecipação por mês antecipado', 0.0249, PCT2, '% ao mês', 'PESQUISADO', 'Faixa 1,99%–3,49% — calculadorabrasil.com.br, jun/2026 (rodada 1).'),
    ('PrazoAntecip', 'Prazo para cair quando antecipado', 1, INT, 'dias', 'ESTIMATIVA', ''),
    ('CheckMix', 'CONFERÊNCIA: soma das formas de pagamento (tem de dar 100%)', '=PctDinheiro+PctPix+PctDebito+PctCredVista+PctParcelado', PCT, '%', 'CÁLCULO', 'Se não der 100%, corrija os percentuais acima.'),
    ('TaxaMediaCartao', 'Custo médio de taxas sobre o total vendido (calculado)', '=PctDinheiro*TaxaDinheiro+PctPix*TaxaPix+PctDebito*TaxaDebito+PctCredVista*TaxaCredVista+PctParcelado*(TaxaParcelado+Antecipar*TaxaAntecipMes*(NParcelas+1)/2)', PCT2, '%', 'CÁLCULO', 'Média ponderada ≈ 2,6% (o Agente 7 estimou ≈ 2,5%; a rodada 1 usava ~3,5%). Se antecipar, soma o custo da antecipação.'),
    ('sec', '4. Custos que variam com a venda'),
    ('Comissao', 'Comissão da equipe sobre a venda dela', 0.02, PCT, '%', 'ESTIMATIVA', 'Agente 7: 2% da venda líquida de cada uma'),
    ('PctComissionada', 'Parte das vendas feita pela equipe (a venda do dono não gera comissão)', 0.85, PCT, '%', 'ESTIMATIVA', 'Agente 7: gerente 40% + vendedora 45% + dono 15%'),
    ('DSRComissao', 'DSR (descanso semanal) sobre a comissão', 0.167, PCT, '% da comissão', 'ESTIMATIVA', 'Súmula 27 do TST (Agente 7). ≈ 1 domingo/feriado para cada 6 dias úteis. O contador calcula o valor exato.'),
    ('ComissaoCaixa', 'Comissão que SAI DO CAIXA, em % da venda total (calculado)', '=Comissao*PctComissionada*(1+DSRComissao)*(1+FGTS)', PCT2, '%', 'CÁLCULO', 'comissão + DSR + FGTS, pagos no mês seguinte'),
    ('ComissaoDRE', 'Custo total da comissão no DRE, em % da venda total (calculado)', '=Comissao*PctComissionada*(1+DSRComissao)*(1+FGTS+Provisoes)', PCT2, '%', 'CÁLCULO', 'Inclui 13º e férias sobre a comissão. Agente 1: a comissão de 2% custa ≈ 2,9% da venda comissionada.'),
    ('Sacolas', 'Sacolas, etiquetas e embalagens (reposição)', 0.01, PCT, '%', 'ESTIMATIVA', 'Plano de referência. O kit inicial está no marketing do Agente 6.'),
    ('Frete', 'Frete das compras (média sobre o custo das peças)', 0.04, PCT, '%', 'ESTIMATIVA', 'Agente 4: marcas R$ 661 ÷ R$ 13.416 ≈ 4,9% (Rovitex sem frete); Fortaleza ≈ 2–3% (viagem de R$ 200).'),
    ('PctForaCE', 'Parte das compras feita fora do Ceará', 0.55, PCT, '%', 'ESTIMATIVA', 'Agente 4: marcas R$ 13.416 de R$ 24.412 = 55%'),
    ('ICMSEntrada', 'ICMS Antecipado sobre compras de fora do CE', 0.1625, PCT2, '% da compra', 'ESTIMATIVA', '[PREMISSA] Agente 1: 13% (base simples) a 16,25% (base dupla), sem crédito = custo da peça, pago na entrada. Usei o teto (16,25%), o mais prudente, até o contador confirmar. Rodada 1: 13%; Agente 4: 10%.'),
    ('CustoEntradaPct', 'Acréscimo sobre o custo das peças (frete + ICMS de entrada) (calculado)', '=Frete+PctForaCE*ICMSEntrada', PCT, '%', 'CÁLCULO', ''),
    ('CMVPct', 'Custo das peças ÷ valor recebido na venda (calculado)', '=CustoPeca/(PrecoMedio*(1-Desconto))', PCT, '%', 'CÁLCULO', 'Sem desconto seria 38,8% do preço de etiqueta'),
    ('PctSeparar', 'QUANTO SEPARAR DE CADA VENDA PARA A CONTA DE ESTOQUE (calculado)', '=CMVPct*(1+CustoEntradaPct)', PCT, '%', 'CÁLCULO', 'A regra dos 42% do pedido original era "custo ÷ preço cheio". Com desconto, frete e ICMS de entrada, o certo é este percentual.'),
    ('sec', '5. Reposição de estoque (Agente 4)'),
    ('SemRep1', 'Semana da 1ª reposição (seg 01/03 = semana 9)', 9, INT, 'semana nº', 'ESTIMATIVA', 'Agente 4 (calendario-compras.md): Reposição 1 em 01/03'),
    ('IntervaloRep', 'Intervalo entre reposições', 2, INT, 'semanas', 'ESTIMATIVA', 'Agente 4: reposição quinzenal (01/03, 15/03, 29/03, 12/04...)'),
    ('FatorRep', 'Reposição = custo do que vendeu na quinzena × este fator', 1.0, PCT, '%', 'DECISÃO', 'Pedido ao Agente 5: repor 100% do custo vendido (prudente para o caixa). A regra do Agente 4 é 80% (estoque mais enxuto). Mude para 80% para ver o efeito.'),
    ('Rep1Min', 'Valor mínimo da 1ª reposição (reforço do Dia da Mulher)', 3500, RS, 'R$', 'ESTIMATIVA', 'Agente 4: reserva de R$ 3.500 para 01/03, que não se toca antes'),
    ('RepPiso', 'Valor mínimo de qualquer reposição', 1000, RS, 'R$', 'ESTIMATIVA', 'Agente 4: piso de R$ 1.000'),
    ('sec', '6. Encargos e datas de pagamento (os salários estão na aba Custos fixos)'),
    ('FGTS', 'FGTS sobre salários', 0.08, PCT, '%', 'PESQUISADO', 'Lei 8.036/1990. No Simples (Anexo I) a cota patronal do INSS já vem dentro do DAS (Agente 1).'),
    ('Provisoes', '13º + férias + 1/3 + FGTS sobre eles (provisão mensal)', 0.21, PCT, '% do salário', 'ESTIMATIVA', '1/12 (13º) + 1/12 × 4/3 (férias + 1/3) = 19,4%, + 8% de FGTS ≈ 21%. Com o FGTS mensal dá os ~29% de encargos do Agente 1. Não sai do caixa nos 90 dias, mas é custo: guarde.'),
    ('DiaFolha', 'Dia do mês seguinte em que paga salário e comissão', 6, INT, 'dia', 'ESTIMATIVA', 'Lei: até o 5º dia útil (CLT art. 459; Agente 1). Dia 6 ≈ 5º dia útil.'),
    ('DiaFGTS', 'Dia do mês seguinte em que paga o FGTS', 20, INT, 'dia', 'PESQUISADO', 'FGTS Digital: até o dia 20 do mês seguinte (Agente 1)'),
    ('DiaDAS', 'Dia do mês seguinte em que vence o DAS (Simples)', 20, INT, 'dia', 'PESQUISADO', 'LC 123/2006 art. 21; se cair em fim de semana, passa para o dia útil seguinte (Agente 1: DAS de fevereiro em 22/03/2027).'),
    ('AliqSimplesMin', 'Alíquota efetiva mínima do Simples usada no plano', 0.057, PCT2, '%', 'ESTIMATIVA', 'Agente 1 (resumo 01, item 3): realista 5,68% → usar ~5,7%. A planilha usa o MAIOR entre 5,7% e a alíquota calculada pelas faixas (prudente). Rodada 1: 4% a 5,3%.'),
    ('sec', '7. Dinheiro do dono, reservas e regras de caixa'),
    ('AporteInicial', 'Aporte inicial do dono na conta da empresa', 120000, RS, 'R$', 'DECISÃO', 'Mínimo disponível informado pelo dono. Até a conta PJ abrir (29/01, Agente 1), os gastos de janeiro saem da conta pessoal e viram capital integralizado (com recibo e nota em nome da empresa).'),
    ('SemanaAporte', 'Semana do aporte inicial', 1, INT, 'semana nº', 'DECISÃO', ''),
    ('AporteExtra', 'Aporte extra (o restante do dinheiro do dono)', 30000, RS, 'R$', 'DECISÃO', 'FECHAMENTO: com os valores reais, os R$ 120 mil não bastam (ver Fluxo). Os R$ 30 mil que estavam guardados entram na semana indicada abaixo.'),
    ('SemanaAporteExtra', 'Semana do aporte extra', 5, INT, 'semana nº', 'DECISÃO', 'Semana 5 = 01/02, antes do pico de pagamentos de fevereiro. Teste outras semanas: o Fluxo mostra se falta dinheiro.'),
    ('DinheiroMin', 'Dinheiro disponível do dono — mínimo', 120000, RS, 'R$', 'DONO', 'respostas-do-dono.md'),
    ('DinheiroMax', 'Dinheiro disponível do dono — máximo (teto)', 150000, RS, 'R$', 'DONO', 'respostas-do-dono.md'),
    ('Colchao', 'Saldo mínimo de segurança na conta (colchão)', 10000, RS, 'R$', 'ESTIMATIVA', '≈ 1,2 mês de custos fixos. Abaixo disso, acende o alerta.'),
    ('MesesGiro', 'Meses de custo fixo guardados como capital de giro', 3, INT, 'meses', 'ESTIMATIVA', 'Loja nova leva de 3 a 6 meses para se pagar'),
    ('PctReserva', 'Reserva de imprevistos (sobre estrutura, equipamentos, adequação, legalização e pré-operacional)', 0.10, PCT, '%', 'ESTIMATIVA', 'Mesmo critério do plano de referência (10%)'),
    ('UsarCortes', 'Usar a VERSÃO COM CORTES do investimento? (0 = não, 1 = sim)', 1, INT, '0 ou 1', 'DECISÃO', 'RECOMENDADO = 1 (depende do ok do dono): sem os cortes o investimento passa do teto de R$ 150 mil. Aba Investimento, coluna E. Ponha 0 para ver a versão sem cortes.'),
    ('PctRetirada', 'Retirada máxima do dono: % do lucro do mês anterior', 0.5, PCT, '%', 'DECISÃO', 'Regra de retirada (aba Contas a pagar e receber)'),
    ('MesesSemRetirada', 'Meses de loja aberta sem nenhuma retirada', 3, INT, 'meses', 'DECISÃO', 'O dono já disse que não fará retirada no início'),
    ('sec', '8. Referências (só para comparar)'),
    ('PERef', 'Ponto de equilíbrio do plano de referência (nov/2026)', 12373, RS, 'R$/mês', 'REFERÊNCIA', 'contexto-comum — calculado com só 1 vendedora; refeito na aba Metas'),
    ('InvRef', 'Investimento total do plano de referência (nov/2026)', 117178, RS, 'R$', 'REFERÊNCIA', 'contexto-comum'),
    ('InvRodada1', 'Investimento total da 1ª rodada do Agente 5 (10/12/2026)', 121115, RS, 'R$', 'REFERÊNCIA', 'entregas/05-financeiro/plano-financeiro-rodada-1.md'),
]
r = 5
PROW = {}
for item in P:
    if item[0] == 'sec':
        for c in range(1, 6):
            wp.cell(row=r, column=c).fill = SUB
        wp.cell(row=r, column=1, value=item[1]).font = B
        r += 1
        continue
    n, lab, val, fmt, un, tipo, fonte = item
    put(wp, f'A{r}', lab)
    is_calc = isinstance(val, str) and val.startswith('=')
    put(wp, f'B{r}', val, fmt, None if is_calc else YEL, B if is_calc else None)
    put(wp, f'C{r}', un)
    put(wp, f'D{r}', tipo)
    put(wp, f'E{r}', fonte, wrap=True)
    name(n, f"Premissas!$B${r}")
    PROW[n] = r
    r += 1

# Tabela mensal
r += 1
MT0 = r
for c in range(1, 6):
    wp.cell(row=r, column=c).fill = SUB
wp.cell(row=r, column=1, value='9. Sazonalidade, rampa de loja nova e dias de venda por mês').font = B
r += 1
header(wp, r, ['Mês', 'Sazonalidade', 'Rampa (loja nova)', 'Dias de venda (calculado)', 'Observação'])
r += 1
months = [D(2027, m, 1) for m in range(1, 13)] + [D(2028, 1, 1), D(2028, 2, 1)]
saz = {1: 0.75, 2: 0.75, 3: 1.0, 4: 1.0, 5: 1.25, 6: 1.0, 7: 1.0, 8: 1.0, 9: 1.10, 10: 1.0, 11: 1.0, 12: 1.70}
obs = {1: 'Montagem (sem vendas)', 2: 'Abre 27/02 (1 dia de venda). Rampa 1º mês', 3: 'Dia da Mulher 08/03; Páscoa 28/03. Rampa 1º mês (70%)',
       4: 'Rampa 2º mês (85%)', 5: 'Dia das Mães 09/05 (saz 1,25)', 9: 'Festa de São Francisco (24/09–04/10)', 12: 'Natal (saz 1,70)'}
MT_FIRST = r
for i, m in enumerate(months):
    put(wp, f'A{r}', m, MES)
    put(wp, f'B{r}', saz[m.month], NUM2, YEL)
    ramp = 0.70 if (m.year == 2027 and m.month in (1, 2, 3)) else (0.85 if (m.year == 2027 and m.month == 4) else 1.0)
    put(wp, f'C{r}', ramp, PCT, YEL)
    put(wp, f'D{r}', f'=COUNTIFS(CalMes,A{r},CalAberto,1)', INT)
    put(wp, f'E{r}', ('Sazonalidade: contexto-comum (ESTIMATIVA). ' if i == 0 else '') + obs.get(m.month, '') + (' (2028)' if m.year == 2028 else ''), wrap=True)
    r += 1
MT_LAST = r - 1
name('TabMes', f'Premissas!$A${MT_FIRST}:$A${MT_LAST}')
name('TabSaz', f'Premissas!$B${MT_FIRST}:$B${MT_LAST}')
name('TabRampa', f'Premissas!$C${MT_FIRST}:$C${MT_LAST}')
name('TabDias12', f'Premissas!$D${MT_FIRST+2}:$D${MT_LAST}')  # mar/27 a fev/28

# Feriados
r += 1
for c in range(1, 6):
    wp.cell(row=r, column=c).fill = SUB
wp.cell(row=r, column=1, value='10. Feriados em que a loja fica FECHADA (nacionais e estaduais do CE; os municipais de Canindé estão PENDENTES)').font = B
r += 1
header(wp, r, ['Data', 'Feriado', '', '', 'Observação'])
r += 1
fer = [(D(2027, 3, 19), 'São José (feriado estadual do CE)'), (D(2027, 3, 25), 'Data Magna do Ceará (feriado estadual)'), (D(2027, 3, 26), 'Sexta-feira Santa'), (D(2027, 4, 21), 'Tiradentes'), (D(2027, 5, 1), 'Dia do Trabalho'),
       (D(2027, 9, 7), 'Independência'), (D(2027, 10, 12), 'N. Sra. Aparecida'), (D(2027, 11, 2), 'Finados'),
       (D(2027, 11, 15), 'Proclamação da República'), (D(2027, 11, 20), 'Consciência Negra'), (D(2027, 12, 25), 'Natal'),
       (D(2028, 1, 1), 'Confraternização'), (None, ''), (None, ''), (None, '')]
ferobs = {D(2027, 3, 19): 'Agente 7: fechar até a CCT de Canindé autorizar trabalho em feriado (Portaria MTE 1.316/2026, Agente 1).', D(2027, 3, 25): 'Agente 7: idem. Se a CCT autorizar, apague a linha e a loja abre.'}
F1 = r
for d, nm in fer:
    put(wp, f'A{r}', d, DT, YEL)
    put(wp, f'B{r}', nm, None, YEL)
    put(wp, f'E{r}', 'Linha livre: inclua feriados municipais de Canindé' if d is None else ferobs.get(d, 'Feriado nacional (lei federal). Corpus Christi (27/05) é ponto facultativo: loja aberta.'))
    r += 1
name('Feriados', f'Premissas!$A${F1}:$A${r-1}')

# Simples Nacional
r += 1
for c in range(1, 6):
    wp.cell(row=r, column=c).fill = SUB
wp.cell(row=r, column=1, value='11. Simples Nacional — Anexo I (comércio): faixas de receita bruta em 12 meses').font = B
r += 1
header(wp, r, ['Faixa (receita em 12 meses até)', 'Alíquota nominal', 'Parcela a deduzir', '', 'Fonte'])
r += 1
sn = [(180000, 0.04, 0), (360000, 0.073, 5940), (720000, 0.095, 13860), (1800000, 0.107, 22500)]
for i, (lim, al, de) in enumerate(sn, 1):
    put(wp, f'A{r}', lim, RS, YEL)
    put(wp, f'B{r}', al, PCT2, YEL)
    put(wp, f'C{r}', de, RS, YEL)
    put(wp, f'E{r}', 'PESQUISADO: LC 123/2006, Anexo I, redação da LC 155/2016. Alíquota efetiva = (receita 12m × nominal − dedução) ÷ receita 12m.' if i == 1 else '')
    name(f'SN_Lim{i}', f'Premissas!$A${r}')
    name(f'SN_Ali{i}', f'Premissas!$B${r}')
    name(f'SN_Ded{i}', f'Premissas!$C${r}')
    r += 1
wp.freeze_panes = 'B5'


def aliq_formula(R):
    return (f'=IF({R}<=SN_Lim1,SN_Ali1,IF({R}<=SN_Lim2,({R}*SN_Ali2-SN_Ded2)/{R},'
            f'IF({R}<=SN_Lim3,({R}*SN_Ali3-SN_Ded3)/{R},({R}*SN_Ali4-SN_Ded4)/{R})))')


# ---------------------------------------------------------------- CUSTOS FIXOS
wc = wb.create_sheet('Custos fixos')
title(wc, 'CUSTOS FIXOS E FOLHA — valor mensal, quando começa, quando termina e quando se paga',
      'Amarelo = premissa. As colunas de mês calculam o custo de cada mês (proporcional se começar ou terminar no meio do mês). O bloco de baixo mostra a data em que cada conta sai do caixa.')
CF_MONTHS = months  # 14 meses
CFC = 8  # coluna H = jan/2027
header(wc, 3, ['Item', 'Valor mensal', 'Começa em', 'Termina em (vazio = sem fim)', 'Dia de pagamento (mês seguinte)', 'Tipo', 'Fonte / observação'] + [None] * 14)
for j, m in enumerate(CF_MONTHS):
    c = wc.cell(row=3, column=CFC + j, value=m)
    c.number_format = MES
    c.fill = HDR
    c.font = WF
    c.border = BOX
wc.column_dimensions['A'].width = 44
wc.column_dimensions['B'].width = 13
wc.column_dimensions['C'].width = 12
wc.column_dimensions['D'].width = 12
wc.column_dimensions['E'].width = 13
wc.column_dimensions['F'].width = 10
wc.column_dimensions['G'].width = 60
for j in range(14):
    wc.column_dimensions[L(CFC + j)].width = 10
cf_items = [
    ('Salário da gerente (CLT)', 2500, D(2027, 2, 1), None, '=DiaFolha', 'Folha', 'DONO: começa em 01/02/2027 (resposta 17; o Agente 7 sugeria 25/01). Salário: ESTIMATIVA confirmada pelo Agente 7 (R$ 2.500). [CONFIRMAR] piso da CCT de Canindé.'),
    ('Salário da vendedora (CLT)', 1800, D(2027, 2, 15), None, '=DiaFolha', 'Folha', 'Agente 7: começa em 15/02/2027, R$ 1.800 (piso do comerciário 2027 estimado em R$ 1.700–1.800; CCT de outra cidade do CE: R$ 1.701,78 em 2026, Agente 1).'),
    ('FGTS (8% dos salários)', '=FGTS', None, None, '=DiaFGTS', 'Folha', 'Calculado sobre as duas linhas de cima'),
    ('Energia elétrica (luz + 2 ar-condicionados)', 1010, D(2027, 2, 1), None, 10, 'Outros', 'Agente 2 (resumo 02, item 8): luz + ar ≈ R$ 1.010/mês (ESTIMATIVA). Rodada 1: R$ 855. Prudente: valor cheio já na montagem.'),
    ('Água', 80, D(2027, 2, 1), None, 10, 'Outros', 'ESTIMATIVA'),
    ('Contador (com folha de 2 funcionárias)', 550, D(2027, 1, 1), None, 10, 'Outros', 'ESTIMATIVA (referência R$ 450 + folha; SLU pode custar R$ 50–100 a mais, Agente 1). Começa em janeiro com a abertura.'),
    ('Internet fibra + chip de dados do celular da loja', 160, D(2027, 2, 1), None, 10, 'Outros', 'Agente 7: fibra R$ 110 + chip R$ 50 (ESTIMATIVA). Contratar até 15/01.'),
    ('Sistema de vendas e estoque (Bling Mercúrio)', 110, D(2027, 2, 1), None, 10, 'Outros', 'Agente 7: R$ 110/mês (PESQUISADO); 30 dias grátis no teste de janeiro.'),
    ('Tags, ribbon e bobinas de reposição', 60, D(2027, 3, 1), None, 10, 'Outros', 'Agente 7 (ESTIMATIVA)'),
    ('Marketing mensal (impulsionamento, brindes, fotos)', 700, D(2027, 3, 1), None, 10, 'Outros', 'Agente 6: R$ 700/mês a partir de março (março, abril e maio já distribuídos em orcamento-marketing.md)'),
    ('Limpeza, escritório, café', 150, D(2027, 3, 1), None, 10, 'Outros', 'ESTIMATIVA'),
    ('Seguro da loja (incêndio e roubo)', 100, D(2027, 3, 1), None, 10, 'Outros', 'ESTIMATIVA'),
    ('Manutenção, certificado digital e outros', 170, D(2027, 3, 1), None, 10, 'Outros', 'ESTIMATIVA (inclui R$ 17/mês do certificado A1, Agente 7)'),
    ('Tarifa da conta PJ', 60, D(2027, 2, 1), None, 10, 'Outros', 'ESTIMATIVA (Agente 1: R$ 0 a R$ 80/mês). As maquininhas foram compradas (sem aluguel).'),
    ('Reforço do Dia das Mães (intermitente)', 600, D(2027, 5, 1), D(2027, 5, 31), '=DiaFolha', 'Outros', 'Agente 7: reforço intermitente ≈ R$ 550–650 em maio. Decisão em 10/04.'),
    ('Pró-labore do dono', 0, D(2027, 3, 1), None, '=DiaFolha', 'Outros', 'DONO: sem retirada no início. Perguntar ao contador se precisa de pró-labore mínimo (≈ R$ 180/mês de INSS, Agente 1).'),
    ('Provisão de 13º e férias (+FGTS)', '=Provisoes', None, None, None, 'Provisão', 'Custo do mês que só sai do caixa nas férias e no 13º (fora dos 90 dias). Entra no DRE, não no fluxo.'),
]
CF0 = 4
for i, (lab, val, ini, fim, dia, tipo, fonte) in enumerate(cf_items):
    rr = CF0 + i
    put(wc, f'A{rr}', lab)
    calc = isinstance(val, str)
    put(wc, f'B{rr}', val, PCT if calc else RS, None if calc else YEL)
    put(wc, f'C{rr}', ini, DT, YEL if ini else None)
    put(wc, f'D{rr}', fim, DT, YEL if not calc else None)
    if dia is None:
        put(wc, f'E{rr}', '—')
    else:
        put(wc, f'E{rr}', dia, INT, None if isinstance(dia, str) else YEL)
    put(wc, f'F{rr}', tipo)
    put(wc, f'G{rr}', fonte, wrap=True)
    for j in range(14):
        col = L(CFC + j)
        if calc:
            f = f'=$B{rr}*({col}{CF0}+{col}{CF0+1})'
        else:
            f = (f'=$B{rr}*MAX(0,MIN(1,(MIN(EOMONTH({col}$3,0),IF($D{rr}="",EOMONTH({col}$3,0),$D{rr}))'
                 f'-MAX($C{rr},{col}$3)+1)/DAY(EOMONTH({col}$3,0))))')
        put(wc, f'{col}{rr}', f, RS)
CF_LAST_CASH = CF0 + len(cf_items) - 2   # ultima linha que sai do caixa (pro-labore)
CF_PROV = CF0 + len(cf_items) - 1
rt = CF_PROV + 1
put(wc, f'A{rt}', 'TOTAL QUE SAI DO CAIXA (competência do mês)', font=B, fill=TOT)
put(wc, f'A{rt+1}', 'TOTAL DE CUSTO FIXO DO MÊS (com provisões)', font=B, fill=TOT)
for j in range(14):
    col = L(CFC + j)
    put(wc, f'{col}{rt}', f'=SUM({col}{CF0}:{col}{CF_LAST_CASH})', RS, TOT, B)
    put(wc, f'{col}{rt+1}', f'={col}{rt}+{col}{CF_PROV}', RS, TOT, B)
# mes "normal" = jun/27
jun = L(CFC + 5)
name('FixoCaixaMes', f"'Custos fixos'!${jun}${rt}")
name('FixoEconMes', f"'Custos fixos'!${jun}${rt+1}")
put(wc, f'G{rt}', 'Mês cheio de referência = jun/2027 (todas as contas já correndo)', border=False)
# bloco de datas de pagamento
d0 = rt + 4
wc[f'A{d0-1}'] = 'DATA EM QUE CADA CONTA SAI DO CAIXA (mês seguinte, no dia indicado na coluna E; FGTS antecipa se cair em fim de semana)'
wc[f'A{d0-1}'].font = B
for i in range(len(cf_items) - 1):
    rr = CF0 + i
    dr = d0 + i
    put(wc, f'A{dr}', f'=A{rr}')
    for j in range(14):
        col = L(CFC + j)
        if i == 2:  # FGTS: antecipa para o dia util anterior
            f = f'=WORKDAY(DATE(YEAR({col}$3),MONTH({col}$3)+1,$E{rr})+1,-1)'
        else:
            f = f'=DATE(YEAR({col}$3),MONTH({col}$3)+1,$E{rr})'
        put(wc, f'{col}{dr}', f, DTS)
C1, C14 = L(CFC), L(CFC + 13)
FOLHA_V = f"'Custos fixos'!${C1}${CF0}:${C14}${CF0+2}"
FOLHA_D = f"'Custos fixos'!${C1}${d0}:${C14}${d0+2}"
OUT_V = f"'Custos fixos'!${C1}${CF0+3}:${C14}${CF_LAST_CASH}"
OUT_D = f"'Custos fixos'!${C1}${d0+3}:${C14}${d0+len(cf_items)-2}"
wc.freeze_panes = 'H4'

# ---------------------------------------------------------------- CALENDARIO (apoio)
wk = wb.create_sheet('Calendário')
title(wk, 'CALENDÁRIO DIÁRIO (aba de apoio — não precisa mexer)',
      'Cada linha é um dia. Calcula se a loja abre, as vendas de cada cenário e o dia em que o dinheiro de cada forma de pagamento cai na conta.')
start = D(2027, 1, 4)
end = D(2028, 2, 29)
ndays = (end - start).days + 1
K0 = 5
KL = K0 + ndays - 1
base_cols = ['Data', 'Semana nº', 'Mês', 'Dia da semana (1=seg)', 'Feriado?', 'Loja aberta?', 'Sazonalidade', 'Rampa', 'Fator do dia']
scen = [('Pess', 'VendasPess', 'PESSIMISTA'), ('Real', 'VendasReal', 'REALISTA'), ('Otim', 'VendasOtim', 'OTIMISTA')]
sc_cols = ['Vendas (nº)', 'Faturamento', 'Custo das peças', 'Entra: dinheiro+Pix', 'Entra: débito', 'Entra: crédito à vista', 'Entra: parcelado']
labels = base_cols[:]
for s in scen:
    labels += [f'{s[2]} · {c}' for c in sc_cols]
header(wk, 4, labels)
for i in range(len(labels)):
    wk.column_dimensions[L(i + 1)].width = 12
name('CalData', f'Calendário!$A${K0}:$A${KL}')
name('CalSemana', f'Calendário!$B${K0}:$B${KL}')
name('CalMes', f'Calendário!$C${K0}:$C${KL}')
name('CalAberto', f'Calendário!$F${K0}:$F${KL}')
SC = {}
for si, s in enumerate(scen):
    b = 10 + 7 * si
    cols = {k: L(b + k) for k in range(7)}
    SC[s[0]] = cols
    for k, nm in enumerate(['Vend', 'Rec', 'CMV', 'Pix', 'Deb', 'CV', 'Parc']):
        name(f'Cal{nm}_{s[0]}', f'Calendário!${cols[k]}${K0}:${cols[k]}${KL}')
for i in range(ndays):
    rr = K0 + i
    wk[f'A{rr}'] = '=DataInicio' if i == 0 else f'=A{rr-1}+1'
    wk[f'A{rr}'].number_format = DT
    wk[f'B{rr}'] = f'=INT((A{rr}-DataInicio)/7)+1'
    wk[f'C{rr}'] = f'=DATE(YEAR(A{rr}),MONTH(A{rr}),1)'
    wk[f'C{rr}'].number_format = MES
    wk[f'D{rr}'] = f'=WEEKDAY(A{rr},2)'
    wk[f'E{rr}'] = f'=IF(COUNTIF(Feriados,A{rr})>0,1,0)'
    wk[f'F{rr}'] = f'=IF(AND(A{rr}>=DataAbertura,D{rr}<7,E{rr}=0),1,0)'
    wk[f'G{rr}'] = f'=IFERROR(INDEX(TabSaz,MATCH(C{rr},TabMes,0)),1)'
    wk[f'H{rr}'] = f'=IFERROR(INDEX(TabRampa,MATCH(C{rr},TabMes,0)),1)'
    wk[f'I{rr}'] = f'=F{rr}*G{rr}*H{rr}*IF(A{rr}=DataAbertura,FatorInauguracao,1)'
    for s in scen:
        c = SC[s[0]]
        rec = f'Cal Rec_{s[0]}'.replace(' ', '')
        wk[f'{c[0]}{rr}'] = f'=$I{rr}*{s[1]}'
        wk[f'{c[0]}{rr}'].number_format = NUM2
        wk[f'{c[1]}{rr}'] = f'={c[0]}{rr}*TicketLiq'
        wk[f'{c[2]}{rr}'] = f'={c[0]}{rr}*PecasVenda*CustoPeca'
        wk[f'{c[3]}{rr}'] = f'={c[1]}{rr}*(PctDinheiro*(1-TaxaDinheiro)+PctPix*(1-TaxaPix))'
        wk[f'{c[4]}{rr}'] = f'=SUMIFS({rec},CalData,A{rr}-PrazoDebito)*PctDebito*(1-TaxaDebito)'
        wk[f'{c[5]}{rr}'] = f'=SUMIFS({rec},CalData,A{rr}-PrazoCredVista)*PctCredVista*(1-TaxaCredVista)'
        parts = '+'.join([f'SUMIFS({rec},CalData,A{rr}-DiasParcela)'] +
                         [f'IF(NParcelas>={k},SUMIFS({rec},CalData,A{rr}-{k}*DiasParcela),0)' for k in range(2, 6)])
        wk[f'{c[6]}{rr}'] = (f'=IF(Antecipar=1,SUMIFS({rec},CalData,A{rr}-PrazoAntecip)*PctParcelado*(1-TaxaParcelado-TaxaAntecipMes*(NParcelas+1)/2),'
                             f'PctParcelado*(1-TaxaParcelado)/NParcelas*({parts}))')
        for k in range(1, 7):
            wk[f'{c[k]}{rr}'].number_format = '#,##0'
wk.freeze_panes = 'B5'

# ---------------------------------------------------------------- INVESTIMENTO
wi = wb.create_sheet('Investimento', 2)
title(wi, 'ORÇAMENTO DE INVESTIMENTO (FECHAMENTO) — quanto custa abrir a loja e quanto sobra do dinheiro do dono',
      'Valores reais dos Agentes 1, 2, 4, 6 e 7 e decisões do dono. Coluna D = valor do fechamento; coluna E = versão com cortes (Premissas: UsarCortes). O resumo por grupo soma sozinho.')
for cc, w in zip('ABCDEFGH', [26, 58, 14, 14, 14, 14, 12, 70]):
    wi.column_dimensions[cc].width = w
SEM = {'w': None}
MKT_W = {1: 304, 2: 1419, 3: 49, 4: 1264, 5: 204, 6: 84, 7: 464, 8: 1712}  # Agente 6, orcamento-marketing.md
F20 = 'FORA dos R$ 20 mil [PREMISSA]: '
items = [
    # (grupo, item, valor, valor com cortes, tipo, quem, observacao, (pct 1a, sem 1a, sem saldo) ou 'MKT')
    ('Estoque inicial', 'Marcas de fora do CE — pedido de pronta entrega (Lunender, Rudély, Lenis, Rovitex, Bella Herança)', 13416, 13416, 'ESTIMATIVA', 'Agente 4', '306 peças. Pago antecipado em 25–29/01 (depois do CNPJ + IE de 22/01). Chega de 10 a 19/02.', (1, 4, 4)),
    ('Estoque inicial', 'Fortaleza — Viagem 1 (Destak, Kjota Plus, MS Brand, Q\'chick Jeans)', 8520, 8520, 'ESTIMATIVA', 'Agente 4', 'Qui 28/01, no carro. O dono vai sozinho (resposta 17).', (1, 4, 4)),
    ('Estoque inicial', 'Fortaleza — Viagem 2 (Girls Chick, acessórios dos polos, verba de ajuste de R$ 588)', 3064, 3064, 'ESTIMATIVA', 'Agente 4', 'Qui 18/02', (1, 7, 7)),
    ('Estoque inicial', 'Frete das marcas (FOB)', 661, 661, 'ESTIMATIVA', 'Agente 4', 'Pago na chegada (15–19/02)', (1, 7, 7)),
    ('Estoque inicial', 'ICMS Antecipado das compras de fora do CE (marcas × % da aba Premissas)', 'ICMS', 'ICMS', 'CÁLCULO', 'Agente 1', '[PREMISSA] 16,25% (teto do Agente 1), pago na entrada da mercadoria, sem parcelar. O Agente 4 usou 10% (R$ 1.342). A confirmar com o contador.', (1, 7, 7)),
    ('Estrutura interna', 'Mobiliário feito pela marcenaria (valor fechado pelo dono)', 20000, 20000, 'DONO', 'Dono / Agente 2', 'DENTRO dos R$ 20 mil [PREMISSA]: painel canaletado, cremalheiras, barras, braços e prateleiras, araras de chão e giratória, mesas-ilha, nichos de acessórios, balcão do caixa com rebaixo acessível, tablado da vitrine, estantes e bancada do estoque e a montagem. Na lista on-line do Agente 2 esses itens somavam R$ 18.213. Pagamento [PREMISSA]: 50% no fechamento (até 12/01) e 50% na entrega (02–05/02).', (0.5, 2, 5)),
    ('Estrutura interna', 'Manequins: 4 de corpo inteiro + 2 plus size + 1 busto', 4140, 3765, 'PESQUISADO/ESTIMATIVA', 'Agente 2', F20 + 'não é madeira. Pedido on-line em 05–08/01. Corte: 1 manequim plus vira busto (−R$ 375, Agente 2).', (1, 1, 1)),
    ('Estrutura interna', 'Kit dos 4 provadores: espelhos, cortinas de veludo, trilhos, bancos e ganchos', 2496, 2496, 'ESTIMATIVA', 'Agente 2', F20 + 'vidraçaria, costureira e on-line. Trilhos e bancos em jan; espelhos e cortinas em 11–18/02.', (0.3, 2, 7)),
    ('Estrutura interna', 'Espelho focal de 1,00 × 2,00 m', 550, 550, 'ESTIMATIVA', 'Agente 2', F20 + 'vidraçaria de Canindé', (1, 7, 7)),
    ('Estrutura interna', 'Puffs (2) do lounge dos provadores', 420, 420, 'PESQUISADO', 'Agente 2', F20 + 'MadeiraMadeira, 10/12/2026 (com frete estimado)', (1, 1, 1)),
    ('Estrutura interna', 'Decoração: plantas e placas de seção', 600, 300, 'ESTIMATIVA', 'Agente 2', F20 + 'floricultura e gráfica. Corte: só as placas e 1 planta.', (1, 8, 8)),
    ('Equipamentos', 'Ar-condicionado: 2 splits de 24.000 BTU instalados', 9000, 9000, 'ESTIMATIVA', 'Agentes 2 e 4', '[PREMISSA] não existem no imóvel (pergunta 9 do Agente 2 sem resposta). Deixar ponto para um 3º aparelho de 18.000 BTU.', (0.5, 2, 4)),
    ('Equipamentos', 'Caixa e TI essenciais: notebook, impressoras de cupom e de etiqueta, leitor, gaveta, câmeras + instalação, 2 maquininhas, celular, insumos', 8341, 5741, 'PESQUISADO/ESTIMATIVA', 'Agente 7', 'equipamentos-ti.md. Corte: usar um notebook que o dono já tenha (−R$ 2.600).', (0.79, 3, 5)),
    ('Equipamentos', 'Nobreak e cofre (recomendados)', 750, 0, 'ESTIMATIVA', 'Agente 7', 'Corte: comprar em abril, com a loja já vendendo.', (1, 5, 5)),
    ('Equipamentos', 'Cabides de veludo (600)', 877, 877, 'PESQUISADO', 'Agente 2', 'Magalu, 10/12/2026. Saiu da lista de estrutura do Agente 2 e veio para cá.', (1, 2, 2)),
    ('Equipamentos', 'Vaporizador de roupas', 350, 350, 'ESTIMATIVA', 'Agente 5', '[PREMISSA] ninguém orçou; os POPs do Agente 7 usam o vaporizador todo dia.', (1, 6, 6)),
    ('Equipamentos', 'Copa da equipe: frigobar, armário e utensílios', 800, 400, 'ESTIMATIVA', 'Agente 5', '[PREMISSA] o Agente 2 previu o apoio da equipe, sem preço. Corte: só frigobar.', (1, 5, 5)),
    ('Equipamentos', 'Som ambiente', 0, 0, 'DECISÃO', 'Agentes 1 e 6', 'Premissa dos Agentes 1, 6 e 7: sem música (evita a licença do ECAD). Se quiser música: ~R$ 800 + ECAD.', (1, 6, 6)),
    ('Adequação do imóvel', 'Iluminação de loja: luminárias, trilhos, spots, plafons, timer e frete', 4104, 3624, 'PESQUISADO/ESTIMATIVA', 'Agente 2', 'Lista do Agente 2 (R$ 5.104 menos o eletricista). Corte: trilho LLumm na promoção (−R$ 480).', (1, 2, 2)),
    ('Adequação do imóvel', 'Eletricista: trilhos, luminárias e circuitos novos', 1000, 1000, 'ESTIMATIVA', 'Agente 2', 'Elétrica de 21 a 28/01; trilhos e spots de 02 a 05/02', (0.5, 4, 5)),
    ('Adequação do imóvel', 'Drywall do estoque e dos provadores (~39 m²)', 4290, 4290, 'ESTIMATIVA', 'Agente 2', 'Saiu da lista de estrutura do Agente 2 (é parede, não móvel). Execução de 19 a 23/01.', (0.5, 3, 4)),
    ('Adequação do imóvel', 'Porta do estoque com fechadura', 550, 550, 'ESTIMATIVA', 'Agente 2', 'Material de construção local', (1, 3, 3)),
    ('Adequação do imóvel', 'Pintura de destaque (parede malva, arco, provadores, caixa)', 900, 900, 'ESTIMATIVA', 'Agente 2', 'Pintor local', (1, 4, 4)),
    ('Adequação do imóvel', 'Fachada: ACM com letra-caixa, placa bandeira, adesivos e refletores', 4100, 4100, 'ESTIMATIVA', 'Agente 2', 'Sinal de R$ 1.725 até 15/01 (arte aprovada); saldo na instalação, 11–18/02.', (0.42, 2, 7)),
    ('Adequação do imóvel', 'Adaptação do WC para acessibilidade (porta 0,80 m, barras, lavatório)', 2000, 2000, 'ESTIMATIVA', 'Agentes 2 e 1', '[PREMISSA] faixa de R$ 1.500 a 2.500 (Agente 2). Fica no plano até o Agente 1 confirmar se o alvará exige.', (1, 5, 5)),
    ('Adequação do imóvel', 'Vão e vidro da vitrine, com engenheiro e ART', 5250, 800, 'ESTIMATIVA', 'Agente 2 / dono', '[PREMISSA] meio da faixa de R$ 4.500 a 6.000 (Agente 2), para o plano A da vitrine. Corte = plano B do Agente 2: cômodo vira apoio/estoque e a fachada leva painel com backlight (~R$ 800, ESTIMATIVA).', (0.5, 2, 5)),
    ('Adequação do imóvel', 'Saldo final da obra civil (só se sair deste dinheiro)', 0, 0, 'DONO', 'Dono', 'Premissa: a obra civil é do dono e não sai daqui (contexto-comum).', (1, 2, 2)),
    ('Legalização', 'Honorário de abertura do contador', 500, 500, 'ESTIMATIVA', 'Agente 1', 'Faixa de R$ 0 a 2.500 (muitos não cobram com a mensalidade). Viabilidade protocolada até 18/12/2026.', (1, 1, 1)),
    ('Legalização', 'Junta Comercial (Jucec): registro da SLU', 450, 450, 'ESTIMATIVA', 'Agente 1', 'R$ 100 a 450', (1, 2, 2)),
    ('Legalização', 'Certificado digital e-CNPJ A1', 300, 300, 'ESTIMATIVA', 'Agente 1', 'R$ 150 a 300 por ano', (1, 3, 3)),
    ('Legalização', 'Prefeitura: viabilidade, inscrição municipal, alvará e letreiro', 1000, 1000, 'ESTIMATIVA', 'Agente 1', 'R$ 150 a 1.200 + letreiro R$ 0–300', (0.3, 1, 7)),
    ('Legalização', 'Taxa do Corpo de Bombeiros (CBMCE)', 400, 400, 'ESTIMATIVA', 'Agente 1', 'R$ 50 a 400. Certificado até 19/02.', (1, 7, 7)),
    ('Legalização', 'Equipamentos contra incêndio: 2 extintores ABC, placas, 4–6 luzes de emergência', 1700, 1700, 'ESTIMATIVA', 'Agente 1', 'R$ 900 a 2.000 (até ~R$ 2.800 com laudo elétrico). Instalar até 10/02.', (1, 6, 6)),
    ('Legalização', 'CDC impresso, placas de troca e de pagamento, cópias', 150, 150, 'ESTIMATIVA', 'Agente 1', 'Até 26/02', (1, 8, 8)),
    ('Pré-operacional', 'Marketing de pré-lançamento e inauguração (identidade, sacolas, INPI, convites, carro de som, evento)', 5500, 4700, 'PESQUISADO/ESTIMATIVA', 'Agente 6', 'orcamento-marketing.md: R$ 5.500 por semana (tabela no pé da aba Desembolso). Corte: a lista de cortes do Agente 6 (−R$ 800).', 'MKT'),
    ('Pré-operacional', 'Profissional para organizar o feed do Instagram', 5000, 5000, 'DONO', 'Dono', 'Resposta 15 do dono. [PREMISSA] soma-se ao plano do Agente 6; pacote único pago 50% na contratação (S2) e 50% na inauguração (S8).', (0.5, 2, 8)),
    ('Pré-operacional', 'Viagens de compra a Fortaleza (2 × R$ 200)', 400, 400, 'ESTIMATIVA', 'Agente 4', '28/01 e 18/02', (0.5, 4, 7)),
    ('Pré-operacional', 'Recrutamento (anúncio de vagas, rádio, cartaz)', 150, 150, 'ESTIMATIVA', 'Agente 7', 'R$ 30 a 180', (1, 1, 1)),
    ('Pré-operacional', 'Exames admissionais (2)', 300, 300, 'ESTIMATIVA', 'Agentes 1 e 7', 'Gerente 20–22/01; vendedora 11–12/02', (0.5, 3, 6)),
    ('Pré-operacional', 'Uniformes (3 blusas com logo × 2)', 400, 400, 'ESTIMATIVA', 'Agente 7', '', (1, 6, 6)),
    ('Pré-operacional', 'Material de limpeza, escritório e consumo inicial', 500, 500, 'ESTIMATIVA', 'Agente 5', '', (1, 7, 7)),
]
groups = ['Estoque inicial', 'Estrutura interna', 'Equipamentos', 'Adequação do imóvel', 'Legalização', 'Pré-operacional']
ref = {'Estoque inicial': 42000, 'Estrutura interna': 19771, 'Equipamentos': 17178, 'Adequação do imóvel': 12500,
       'Legalização': 2500, 'Pré-operacional': 6900, 'Folha e contas antes da abertura (jan–fev)': 0,
       'Reserva de imprevistos': 5885, 'Capital de giro': 10444}
rod1 = {'Estoque inicial': 27788, 'Estrutura interna': 19771, 'Equipamentos': 17178, 'Adequação do imóvel': 12500,
        'Legalização': 2500, 'Pré-operacional': 6900, 'Folha e contas antes da abertura (jan–fev)': 6007,
        'Reserva de imprevistos': 5885, 'Capital de giro': 22587}
IT0 = 40
ITL = IT0 + len(items) - 1
header(wi, 4, ['Grupo', 'O que entra', 'FECHAMENTO (agora)', 'Rodada 1 (10/12)', 'Referência (nov/2026)', 'Diferença × rodada 1', '% do total', 'Comentário'])
r = 5
GROW = {}
comments = {
    'Estoque inicial': 'Valores reais do Agente 4 (peças R$ 25.000 + frete + ICMS Antecipado a 16,25%). Viagens foram para o pré-operacional.',
    'Estrutura interna': 'Marcenaria de R$ 20 mil (decisão do dono) + o que não é madeira (manequins, provadores, espelho, puffs, decoração) com preços do Agente 2.',
    'Equipamentos': 'Splits (premissa) + caixa e TI do Agente 7 + cabides, vaporizador e copa. Contra incêndio está em Legalização.',
    'Adequação do imóvel': 'Itens do Agente 2 que não são mobiliário: iluminação, eletricista, drywall, porta, pintura, fachada. + WC acessível e vão da vitrine (premissas prudentes).',
    'Legalização': 'Faixa provável do Agente 1 (R$ 2.300–4.500): usei o topo, com os equipamentos contra incêndio.',
    'Pré-operacional': 'Agente 6 (R$ 5.500) + profissional do feed (R$ 5.000, dono) + viagens, exames, uniformes e consumo.',
    'Folha e contas antes da abertura (jan–fev)': 'Gerente desde 01/02 (dono) e vendedora desde 15/02 + contas da montagem (competência jan–fev).',
    'Reserva de imprevistos': '10% sobre estrutura, equipamentos, adequação, legalização e pré-operacional.',
    'Capital de giro': 'Meses de cobertura × custo fixo mensal que sai do caixa (mês cheio).',
}
for g in groups:
    put(wi, f'A{r}', g)
    put(wi, f'B{r}', 'soma dos itens do grupo (detalhe abaixo)')
    put(wi, f'C{r}', f'=SUMIF($A${IT0}:$A${ITL},A{r},$C${IT0}:$C${ITL})', RS)
    GROW[g] = r
    r += 1
g = 'Folha e contas antes da abertura (jan–fev)'
put(wi, f'A{r}', g, wrap=True)
put(wi, f'B{r}', 'salários, FGTS e contas de jan e fev (aba Custos fixos)')
put(wi, f'C{r}', f"=SUM('Custos fixos'!{L(CFC)}{CF0}:{L(CFC+1)}{CF_LAST_CASH})", RS)
GROW[g] = r
r += 1
g = 'Reserva de imprevistos'
put(wi, f'A{r}', g)
put(wi, f'B{r}', '% de reserva × (estrutura + equipamentos + adequação + legalização + pré-op.)')
put(wi, f'C{r}', f"=PctReserva*(C{GROW['Estrutura interna']}+C{GROW['Equipamentos']}+C{GROW['Adequação do imóvel']}+C{GROW['Legalização']}+C{GROW['Pré-operacional']})", RS)
GROW[g] = r
r += 1
g = 'Capital de giro'
put(wi, f'A{r}', g)
put(wi, f'B{r}', 'meses de cobertura × custo fixo mensal que sai do caixa')
put(wi, f'C{r}', '=MesesGiro*FixoCaixaMes', RS)
GROW[g] = r
r += 1
TOTR = r
put(wi, f'A{r}', 'INVESTIMENTO TOTAL', font=B, fill=TOT)
put(wi, f'B{r}', '', fill=TOT)
put(wi, f'C{r}', f'=SUM(C5:C{r-1})', RS, TOT, B)
put(wi, f'D{r}', f'=SUM(D5:D{r-1})', RS, TOT, B)
put(wi, f'E{r}', f'=SUM(E5:E{r-1})', RS, TOT, B)
put(wi, f'F{r}', f'=C{r}-D{r}', RS, TOT, B)
put(wi, f'G{r}', f'=C{r}/C{r}', PCT, TOT, B)
put(wi, f'H{r}', '', fill=TOT)
for gg, rr in GROW.items():
    put(wi, f'D{rr}', rod1[gg], RS)
    put(wi, f'E{rr}', ref[gg], RS)
    put(wi, f'F{rr}', f'=C{rr}-D{rr}', RS)
    put(wi, f'G{rr}', f'=C{rr}/$C${TOTR}', PCT)
    put(wi, f'H{rr}', comments[gg], wrap=True)
name('InvTotal', f'Investimento!$C${TOTR}')
name('InvGiro', f"Investimento!$C${GROW['Capital de giro']}")
name('InvReserva', f"Investimento!$C${GROW['Reserva de imprevistos']}")
name('InvEstoque', f"Investimento!$C${GROW['Estoque inicial']}")
r += 2
put(wi, f'A{r}', 'COMPARAÇÃO COM O DINHEIRO DO DONO', font=B, fill=SUB)
r += 1
fol_r = GROW['Folha e contas antes da abertura (jan–fev)']
gir_r = GROW['Capital de giro']
cmp_rows = [
    ('Investimento total (versão escolhida em Premissas: UsarCortes)', '=InvTotal'),
    ('Versão SEM cortes (coluna D dos itens)', f'=SUM($D${IT0}:$D${ITL})+C{fol_r}+C{gir_r}+PctReserva*(SUM($D${IT0}:$D${ITL})-SUMIF($A${IT0}:$A${ITL},"Estoque inicial",$D${IT0}:$D${ITL}))'),
    ('Versão COM cortes (coluna E dos itens)', f'=SUM($E${IT0}:$E${ITL})+C{fol_r}+C{gir_r}+PctReserva*(SUM($E${IT0}:$E${ITL})-SUMIF($A${IT0}:$A${ITL},"Estoque inicial",$E${IT0}:$E${ITL}))'),
    ('1ª rodada do Agente 5 (10/12/2026)', '=InvRodada1'),
    ('Plano de referência (nov/2026)', '=InvRef'),
    ('Dinheiro disponível — mínimo', '=DinheiroMin'),
    ('Dinheiro disponível — máximo (teto)', '=DinheiroMax'),
    ('Folga em relação ao teto de R$ 150 mil (negativo = passa)', '=DinheiroMax-InvTotal'),
    ('Parte que é dinheiro guardado (reserva + capital de giro)', '=InvReserva+InvGiro'),
    ('Gasto de verdade (total − reserva − capital de giro)', '=InvTotal-InvReserva-InvGiro'),
]
CMP0 = r
for lab, f in cmp_rows:
    put(wi, f'A{r}', lab)
    wi.merge_cells(f'A{r}:B{r}')
    put(wi, f'C{r}', f, RS)
    r += 1
name('InvSemCortes', f'Investimento!$C${CMP0+1}')
name('InvComCortes', f'Investimento!$C${CMP0+2}')
put(wi, f'A{r}', 'Situação', font=B)
put(wi, f'B{r}', f'=IF(InvTotal<=DinheiroMin,"Cabe no mínimo disponível (R$ 120 mil)",IF(InvTotal<=DinheiroMax,"Passa do mínimo, mas cabe no teto de R$ 150 mil: ver onde cortar","PASSA DO TETO DE R$ 150 MIL: aplicar os cortes (coluna E) antes de comprar"))', font=B)
wi.merge_cells(f'B{r}:H{r}')
put(wi, f'A{IT0-2}', 'DETALHE DOS ITENS — D = valor do fechamento (agentes e dono); E = valor com cortes; C = o que a planilha usa', font=B, border=False)
header(wi, IT0 - 1, ['Grupo', 'Item', 'Valor usado', 'Fechamento', 'Com cortes', 'Tipo', 'Quem detalha', 'Observação (inclui o que está DENTRO e FORA dos R$ 20 mil da marcenaria)'])
for i, (gname, it, val, valc, tipo, agent, ob, sch) in enumerate(items):
    rr = IT0 + i
    put(wi, f'A{rr}', gname)
    put(wi, f'B{rr}', it, wrap=True)
    put(wi, f'C{rr}', f'=IF(UsarCortes=1,E{rr},D{rr})', RS, None, B)
    if val == 'ICMS':
        put(wi, f'D{rr}', f'=D{IT0}*ICMSEntrada', RS)
        put(wi, f'E{rr}', f'=E{IT0}*ICMSEntrada', RS)
    else:
        put(wi, f'D{rr}', val, RS, YEL)
        put(wi, f'E{rr}', valc, RS, YEL)
    put(wi, f'F{rr}', tipo)
    put(wi, f'G{rr}', agent)
    put(wi, f'H{rr}', ob, wrap=True)
wi.freeze_panes = 'A5'

# ---------------------------------------------------------------- DESEMBOLSO
NW = 22
wd = wb.create_sheet('Desembolso semanal', 3)
title(wd, 'CRONOGRAMA DE DESEMBOLSO — o que sai da conta em cada semana (04/01 a 06/06/2027)',
      'Amarelo: % paga na 1ª parcela e as semanas de cada pagamento (combinar com o fornecedor). Semanas 1–13 = os 90 dias; 14–22 = projeção até o início de junho (Dia das Mães).')
WC0 = 8  # coluna H = semana 1
header(wd, 4, ['Grupo', 'Item', 'Valor', '% na 1ª parcela', 'Semana da 1ª parcela', 'Semana do saldo', 'Quem detalha'] + [None] * NW)
wd.column_dimensions['A'].width = 18
wd.column_dimensions['B'].width = 46
for cc, w in zip('CDEFG', [12, 9, 9, 9, 10]):
    wd.column_dimensions[cc].width = w
for j in range(NW):
    col = L(WC0 + j)
    wd.column_dimensions[col].width = 10
    put(wd, f'{col}4', j + 1 if j == 0 else f'={L(WC0+j-1)}4+1', INT, HDR, WF)
    put(wd, f'{col}5', f'=DataInicio+7*({col}4-1)', DTS, SUB)
    put(wd, f'{col}6', f'={col}5+6', DTS, SUB)
put(wd, 'B5', 'início da semana', font=NOTE)
put(wd, 'B6', 'fim da semana', font=NOTE)
DS0 = 8
DSL = DS0 + len(items) - 1
# tabela de % semanal do marketing (fica no pe da aba)
MKT_ROW = None
for i, it in enumerate(items):
    rr = DS0 + i
    ir = IT0 + i
    put(wd, f'A{rr}', f'=Investimento!A{ir}')
    put(wd, f'B{rr}', f'=Investimento!B{ir}')
    put(wd, f'C{rr}', f'=Investimento!C{ir}', RS)
    put(wd, f'G{rr}', f'=Investimento!G{ir}')
    sch = it[7]
    if sch == 'MKT':
        MKT_ROW = rr
        put(wd, f'D{rr}', 'por semana')
        put(wd, f'E{rr}', 'ver tabela')
        put(wd, f'F{rr}', 'no pé')
        continue
    p1, s1, s2 = sch
    put(wd, f'D{rr}', p1, '0%', YEL)
    put(wd, f'E{rr}', s1, INT, YEL)
    put(wd, f'F{rr}', s2, INT, YEL)
    for j in range(NW):
        col = L(WC0 + j)
        put(wd, f'{col}{rr}', f'=IF({col}$4=$E{rr},$C{rr}*$D{rr},0)+IF({col}$4=$F{rr},$C{rr}*(1-$D{rr}),0)', RS)
r = DSL + 1
DTOT_INV = r
put(wd, f'B{r}', 'TOTAL DE INVESTIMENTOS DA SEMANA', font=B, fill=TOT)
put(wd, f'C{r}', f'=SUM(C{DS0}:C{DSL})', RS, TOT, B)
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{r}', f'=SUM({col}{DS0}:{col}{DSL})', RS, TOT, B)
r += 1
put(wd, f'B{r}', 'Conferência: investimentos programados = total dos itens?')
put(wd, f'C{r}', f'=IF(ROUND(SUM({L(WC0)}{DTOT_INV}:{L(WC0+NW-1)}{DTOT_INV})-C{DTOT_INV},0)=0,"OK","CONFERIR SEMANAS")')
r += 1
DEST = r
put(wd, f'B{r}', 'Dos investimentos: compra do estoque inicial (para o saldo de estoque)')
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{r}', f'=SUMIF($A${DS0}:$A${DSL},"Estoque inicial",{col}{DS0}:{col}{DSL})', RS)
r += 2
# compras combinadas (Agente 4), fora do investimento
DCB0 = r + 1
put(wd, f'B{r}', 'COMPRAS DE MERCADORIA JÁ COMBINADAS (Agente 4) — fora do investimento, pagas com o caixa da loja', font=B, fill=SUB)
comb = [
    ('Outono/Inverno 2027 — 1ª entrega (marcas)', 2500, 11, 'Agente 4: pedido de R$ 5.000 fechado até 29/01 [PREMISSA], pago no faturamento (~15/03)'),
    ('Frete + ICMS Antecipado da 1ª entrega O/I', f'=C{DCB0}*(Frete+ICMSEntrada)', 12, 'CÁLCULO (marcas de fora do CE)'),
    ('Outono/Inverno 2027 — 2ª entrega (marcas)', 2500, 15, 'Agente 4: ~15/04 (Dia das Mães)'),
    ('Frete + ICMS Antecipado da 2ª entrega O/I', f'=C{DCB0+2}*(Frete+ICMSEntrada)', 15, 'CÁLCULO'),
    ('Viagem do Dia das Mães a Fortaleza (compra)', 4000, 16, 'Agente 4: qui 22/04, até R$ 4.000'),
    ('Viagem do Dia das Mães (combustível e despesas)', 200, 16, 'Agente 4'),
]
for k, (lab, v, sw, ob) in enumerate(comb):
    rr = DCB0 + k
    put(wd, f'A{rr}', 'Compras combinadas')
    put(wd, f'B{rr}', lab)
    put(wd, f'C{rr}', v, RS, None if isinstance(v, str) else YEL)
    put(wd, f'E{rr}', sw, INT, YEL)
    put(wd, f'G{rr}', ob)
    for j in range(NW):
        col = L(WC0 + j)
        put(wd, f'{col}{rr}', f'=IF({col}$4=$E{rr},$C{rr},0)', RS)
DCBL = DCB0 + len(comb) - 1
DCOMB = DCBL + 1
put(wd, f'B{DCOMB}', 'TOTAL DE COMPRAS COMBINADAS DA SEMANA', font=B, fill=TOT)
put(wd, f'C{DCOMB}', f'=SUM(C{DCB0}:C{DCBL})', RS, TOT, B)
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{DCOMB}', f'=SUM({col}{DCB0}:{col}{DCBL})', RS, TOT, B)
r = DCOMB + 2
DFOL = r
put(wd, f'B{r}', 'Salários e FGTS (aba Custos fixos)')
put(wd, f'B{r+1}', 'Contas fixas: energia, contador, internet etc.')
put(wd, f'B{r+2}', 'TOTAL QUE SAI SEM DEPENDER DE VENDA', font=B, fill=TOT)
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{r}', f'=SUMPRODUCT(({FOLHA_D}>={col}$5)*({FOLHA_D}<={col}$6)*{FOLHA_V})', RS)
    put(wd, f'{col}{r+1}', f'=SUMPRODUCT(({OUT_D}>={col}$5)*({OUT_D}<={col}$6)*{OUT_V})', RS)
    put(wd, f'{col}{r+2}', f'={col}{DTOT_INV}+{col}{DCOMB}+{col}{r}+{col}{r+1}', RS, TOT, B)
DSEMV = r + 2
r += 4
DREAL = r  # preenchido depois (links para o Fluxo)

# ---------------------------------------------------------------- FLUXO DE CAIXA
wf = wb.create_sheet('Fluxo de caixa 3 cenários', 4)
title(wf, 'FLUXO DE CAIXA SEMANAL — 3 cenários (04/01 a 06/06/2027)',
      'Semanas 1–13 = os 90 dias do plano. Semanas 14–22 = projeção até o fim de maio, para ver o Dia das Mães e as parcelas do cartão caindo. Linha amarela = retirada do dono (deixe 0).')
wf.column_dimensions['A'].width = 46
FC0 = 2  # coluna B = semana 1
for j in range(NW):
    wf.column_dimensions[L(FC0 + j)].width = 11
header(wf, 4, ['Semana nº'] + [None] * NW)
for j in range(NW):
    col = L(FC0 + j)
    put(wf, f'{col}4', j + 1 if j == 0 else f'={L(FC0+j-1)}4+1', INT, HDR, WF)
    put(wf, f'{col}5', f'=DataInicio+7*({col}4-1)', DTS, SUB)
    put(wf, f'{col}6', f'={col}5+6', DTS, SUB)
    put(wf, f'{col}7', f'=IF({col}6<DataAbertura,"montagem",IF({col}5<=DataFim90,"90 dias","projeção"))')
put(wf, 'A5', 'Início da semana')
put(wf, 'A6', 'Fim da semana')
put(wf, 'A7', 'Fase')
FIRSTW, LASTW = L(FC0), L(FC0 + NW - 1)
W13 = L(FC0 + 12)
# resumo
put(wf, 'A9', 'RESUMO', font=B, fill=SUB)
header(wf, 9, ['Pessimista', 'Realista', 'Otimista'], col=2)
sumlabels = ['Saldo mínimo nos 90 dias (semanas 1–13)', 'Semana em que acontece', 'Início dessa semana',
             'Saldo mínimo até 06/06 (semanas 1–22)', 'Semana em que acontece', 'Falta de caixa até 06/06 (se negativo)',
             'Saldo no fim dos 90 dias (03/04)', 'Saldo em 06/06', 'Cartões ainda a receber em 06/06',
             'Estoque a custo no fim dos 90 dias (aprox.)', 'Estoque a custo em 06/06 (aprox.)']
for i, lab in enumerate(sumlabels):
    put(wf, f'A{10+i}', lab)
BLK0 = 25
BLK = 36
FROW = {}
for si, s in enumerate(scen):
    r0 = BLK0 + si * BLK
    key = s[0]
    c = SC[key]
    rows = {}
    put(wf, f'A{r0}', f'CENÁRIO {s[2]} — loja madura com ', font=Font(bold=True, color='FFFFFF'), fill=HDR)
    wf[f'A{r0}'] = f'="CENÁRIO {s[2]} — "&TEXT({s[1]},"0")&" vendas/dia (loja madura)"'
    for j in range(NW):
        wf.cell(row=r0, column=FC0 + j).fill = HDR
    lab = ['Vendas no período (nº)', 'Faturamento da semana (vendas)', 'ENTRADAS', 'Saldo inicial da semana',
           'Aporte do dono', 'Dinheiro e Pix (no dia)', 'Débito (D+1)', 'Crédito à vista (D+30)',
           'Crédito parcelado (parcelas de 30 em 30 dias)', 'TOTAL DE ENTRADAS', 'SAÍDAS',
           'Investimentos (aba Desembolso)', 'Reposição quinzenal (custo do que vendeu nas 2 semanas anteriores + frete/ICMS)',
           'Compras já combinadas: O/I e Dia das Mães (Agente 4)',
           'Salários e FGTS', 'Comissões', 'Contas fixas', 'DAS (Simples Nacional)', 'Sacolas e embalagens',
           'Retirada do dono (deixe 0)', 'TOTAL DE SAÍDAS', 'SALDO FINAL DA SEMANA', 'Situação',
           'Cartões a receber no fim da semana (aprox.)', 'Estoque a custo no fim da semana (aprox.)']
    keys = ['vend', 'fat', 'hE', 'si', 'ap', 'pix', 'deb', 'cv', 'parc', 'te', 'hS', 'inv', 'rep', 'oi', 'fol', 'com', 'out',
            'das', 'sac', 'ret', 'ts', 'sf', 'sit', 'car', 'est']
    for k, (kk, ll) in enumerate(zip(keys, lab)):
        rows[kk] = r0 + 1 + k
        bold = kk in ('te', 'ts', 'sf', 'hE', 'hS')
        put(wf, f'A{r0+1+k}', ll, font=B if bold else None, fill=TOT if kk in ('te', 'ts', 'sf') else (SUB if kk in ('hE', 'hS') else None))
    # apoio mensal
    m0 = r0 + 1 + len(keys) + 1
    put(wf, f'A{m0}', 'Apoio mensal (DAS e comissões, pagos no mês seguinte)', font=B, fill=SUB)
    put(wf, f'A{m0+1}', 'Mês')
    put(wf, f'A{m0+2}', 'Faturamento do mês')
    put(wf, f'A{m0+3}', 'DAS do mês (faturamento × alíquota efetiva)')
    put(wf, f'A{m0+4}', 'Data de pagamento do DAS')
    put(wf, f'A{m0+5}', 'Comissões do mês')
    put(wf, f'A{m0+6}', 'Data de pagamento das comissões')
    for j in range(6):  # jan a jun
        col = L(FC0 + j)
        put(wf, f'{col}{m0+1}', D(2027, j + 1, 1), MES)
        put(wf, f'{col}{m0+2}', f'=SUMIFS(CalRec_{key},CalMes,{col}{m0+1})', RS)
        put(wf, f'{col}{m0+3}', f'={col}{m0+2}*Aliq_{key}', RS)
        put(wf, f'{col}{m0+4}', f'=WORKDAY(DATE(YEAR({col}{m0+1}),MONTH({col}{m0+1})+1,DiaDAS)-1,1)', DTS)
        put(wf, f'{col}{m0+5}', f'={col}{m0+2}*ComissaoCaixa', RS)
        put(wf, f'{col}{m0+6}', f'=DATE(YEAR({col}{m0+1}),MONTH({col}{m0+1})+1,DiaFolha)', DTS)
    DASV = f'${L(FC0)}${m0+3}:${L(FC0+5)}${m0+3}'
    DASD = f'${L(FC0)}${m0+4}:${L(FC0+5)}${m0+4}'
    COMV = f'${L(FC0)}${m0+5}:${L(FC0+5)}${m0+5}'
    COMD = f'${L(FC0)}${m0+6}:${L(FC0+5)}${m0+6}'
    R = rows
    cardfactor = 'PctDebito*(1-TaxaDebito)+PctCredVista*(1-TaxaCredVista)+PctParcelado*(1-TaxaParcelado)'
    for j in range(NW):
        col = L(FC0 + j)
        prev = L(FC0 + j - 1)
        wcol = L(WC0 + j)
        f = {
            'vend': f'=SUMIFS(CalVend_{key},CalSemana,{col}$4)',
            'fat': f'=SUMIFS(CalRec_{key},CalSemana,{col}$4)',
            'si': '=0' if j == 0 else f'={prev}{R["sf"]}',
            'ap': f'=IF({col}$4=SemanaAporte,AporteInicial,0)+IF({col}$4=SemanaAporteExtra,AporteExtra,0)',
            'pix': f'=SUMIFS(CalPix_{key},CalSemana,{col}$4)',
            'deb': f'=SUMIFS(CalDeb_{key},CalSemana,{col}$4)',
            'cv': f'=SUMIFS(CalCV_{key},CalSemana,{col}$4)',
            'parc': f'=SUMIFS(CalParc_{key},CalSemana,{col}$4)',
            'te': f'=SUM({col}{R["ap"]}:{col}{R["parc"]})',
            'inv': f"='Desembolso semanal'!{wcol}{DTOT_INV}",
            'rep': (f'=IF(AND({col}$4>=SemRep1,MOD({col}$4-SemRep1,IntervaloRep)=0),MAX(RepPiso,IF({col}$4=SemRep1,Rep1Min,0),'
                    f'SUMIFS(CalCMV_{key},CalSemana,">="&({col}$4-IntervaloRep),CalSemana,"<"&{col}$4)*(1+CustoEntradaPct)*FatorRep),0)'),
            'oi': f"='Desembolso semanal'!{wcol}{DCOMB}",
            'fol': f"='Desembolso semanal'!{wcol}{DFOL}",
            'com': f'=SUMPRODUCT(({COMD}>={col}$5)*({COMD}<={col}$6)*{COMV})',
            'out': f"='Desembolso semanal'!{wcol}{DFOL+1}",
            'das': f'=SUMPRODUCT(({DASD}>={col}$5)*({DASD}<={col}$6)*{DASV})',
            'sac': f'={col}{R["fat"]}*Sacolas',
            'ret': 0,
            'ts': f'=SUM({col}{R["inv"]}:{col}{R["ret"]})',
            'sf': f'={col}{R["si"]}+{col}{R["te"]}-{col}{R["ts"]}',
            'sit': f'=IF({col}{R["sf"]}<0,"FALTA CAIXA",IF({col}{R["sf"]}<Colchao,"abaixo do colchão","ok"))',
            'car': f'=SUMIFS(CalRec_{key},CalSemana,"<="&{col}$4)*({cardfactor})-SUM(${FIRSTW}{R["deb"]}:{col}{R["parc"]})',
            'est': (('=0' if j == 0 else f'={prev}{R["est"]}') + f"+'Desembolso semanal'!{wcol}{DEST}+{col}{R['rep']}+{col}{R['oi']}"
                    f'-SUMIFS(CalCMV_{key},CalSemana,{col}$4)*(1+CustoEntradaPct)'),
        }
        for kk, ff in f.items():
            fmt = NUM1 if kk == 'vend' else (None if kk == 'sit' else RS)
            fill = YEL if kk == 'ret' else (TOT if kk in ('te', 'ts', 'sf') else None)
            put(wf, f'{col}{R[kk]}', ff, fmt, fill, B if kk in ('te', 'ts', 'sf') else None)
    # car: SUM over the deb..parc block of all previous columns (rows deb,cv,parc contiguous)
    sfr = f'${FIRSTW}${R["sf"]}:${LASTW}${R["sf"]}'
    sf13 = f'${FIRSTW}${R["sf"]}:${W13}${R["sf"]}'
    colS = L(2 + si)
    wf[f'{colS}10'] = f'=MIN({sf13})'
    wf[f'{colS}11'] = f'=MATCH({colS}10,{sf13},0)'
    wf[f'{colS}12'] = f'=DataInicio+7*({colS}11-1)'
    wf[f'{colS}13'] = f'=MIN({sfr})'
    wf[f'{colS}14'] = f'=MATCH({colS}13,{sfr},0)'
    wf[f'{colS}15'] = f'=MAX(0,-{colS}13)'
    wf[f'{colS}16'] = f'={W13}{R["sf"]}'
    wf[f'{colS}17'] = f'={LASTW}{R["sf"]}'
    wf[f'{colS}18'] = f'={LASTW}{R["car"]}'
    wf[f'{colS}19'] = f'={W13}{R["est"]}'
    wf[f'{colS}20'] = f'={LASTW}{R["est"]}'
    for rr, fm in zip(range(10, 21), [RS, INT, DT, RS, INT, RS, RS, RS, RS, RS, RS]):
        wf[f'{colS}{rr}'].number_format = fm
        wf[f'{colS}{rr}'].border = BOX
    name(f'MinCaixa90_{key}', f"'Fluxo de caixa 3 cenários'!${colS}$10")
    name(f'SemMin90_{key}', f"'Fluxo de caixa 3 cenários'!${colS}$11")
    name(f'MinCaixa22_{key}', f"'Fluxo de caixa 3 cenários'!${colS}$13")
    FROW[key] = R
    # formatacao condicional do saldo
    rng = f'{FIRSTW}{R["sf"]}:{LASTW}{R["sf"]}'
    wf.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['0'], fill=RED))
    wf.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['Colchao'], fill=ORA))
wf.freeze_panes = 'B8'
put(wf, 'A21', 'Colchão de segurança (Premissas)')
put(wf, 'B21', '=Colchao', RS)
put(wf, 'A22', 'Leitura: vermelho = conta negativa (falta dinheiro); laranja = abaixo do colchão de segurança. Estoque: inclui frete e ICMS; compare com o inicial (~R$ 28 mil).', font=NOTE, border=False)

# Desembolso: linhas que dependem de venda (cenário realista) e saldos
r = DREAL
put(wd, f'B{r}', 'Saídas que dependem de venda — CENÁRIO REALISTA', font=B, fill=SUB)
dl = [('Reposição quinzenal de estoque', 'rep'), ('Comissões (com DSR e FGTS)', 'com'), ('DAS (Simples)', 'das'), ('Sacolas e embalagens', 'sac')]
for k, (lab, kk) in enumerate(dl):
    put(wd, f'B{r+1+k}', lab)
    for j in range(NW):
        put(wd, f'{L(WC0+j)}{r+1+k}', f"='Fluxo de caixa 3 cenários'!{L(FC0+j)}{FROW['Real'][kk]}", RS)
rt2 = r + 1 + len(dl)
put(wd, f'B{rt2}', 'TOTAL A PAGAR NA SEMANA (cenário realista)', font=B, fill=TOT)
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{rt2}', f'={col}{DSEMV}+SUM({col}{r+1}:{col}{rt2-1})', RS, TOT, B)
r = rt2 + 2
put(wd, f'B{r}', 'SALDO DA CONTA NO FIM DA SEMANA', font=B, fill=SUB)
for k, s in enumerate(scen):
    put(wd, f'B{r+1+k}', f'Cenário {s[2].lower()}')
    for j in range(NW):
        put(wd, f'{L(WC0+j)}{r+1+k}', f"='Fluxo de caixa 3 cenários'!{L(FC0+j)}{FROW[s[0]]['sf']}", RS)
    rng = f'{L(WC0)}{r+1+k}:{L(WC0+NW-1)}{r+1+k}'
    wd.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['0'], fill=RED))
    wd.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['Colchao'], fill=ORA))
rr = r + 4
put(wd, f'B{rr}', 'Saldo se a loja NÃO vendesse nada (teste de estresse)')
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{rr}', f"=SUM('Fluxo de caixa 3 cenários'!${FIRSTW}${FROW['Real']['ap']}:{L(FC0+j)}{FROW['Real']['ap']})-SUM(${L(WC0)}${DSEMV}:{col}{DSEMV})", RS)
r = rr + 2
put(wd, f'B{r}', 'SALDO MÍNIMO (90 dias)', font=B, fill=SUB)
put(wd, f'C{r}', 'valor', font=B)
put(wd, f'D{r}', 'semana', font=B)
for k, s in enumerate(scen):
    put(wd, f'B{r+1+k}', f'Cenário {s[2].lower()}')
    put(wd, f'C{r+1+k}', f'=MinCaixa90_{s[0]}', RS)
    put(wd, f'D{r+1+k}', f'=SemMin90_{s[0]}', INT)
# tabela semanal do marketing (Agente 6)
r = r + 6
MKTV = r + 1
put(wd, f'B{r}', 'MARKETING DE PRÉ-LANÇAMENTO POR SEMANA (Agente 6, orcamento-marketing.md) — valores do plano; a linha de cima reparte o valor usado na mesma proporção', font=B, fill=SUB)
put(wd, f'B{MKTV}', 'R$ por semana no plano do Agente 6')
put(wd, f'C{MKTV}', f'=SUM({L(WC0)}{MKTV}:{L(WC0+NW-1)}{MKTV})', RS, None, B)
for j in range(NW):
    col = L(WC0 + j)
    put(wd, f'{col}{MKTV}', MKT_W.get(j + 1, 0), RS, YEL)
    put(wd, f'{col}{MKT_ROW}', f'=IF($C${MKTV}=0,0,$C${MKT_ROW}*{col}${MKTV}/$C${MKTV})', RS)
wd.freeze_panes = 'H7'

# ---------------------------------------------------------------- DRE
wr = wb.create_sheet('DRE', 5)
title(wr, 'DRE SIMPLIFICADA — resultado mês a mês (regime de competência) e projeção de 12 meses',
      'Jan e fev/2027 = montagem (só custos; também aparecem no Investimento). A loja abre em 27/02. "12 meses" = mar/2027 a fev/2028. Lucro aqui NÃO é dinheiro no caixa: veja o Fluxo.')
wr.column_dimensions['A'].width = 52
for j in range(14):
    wr.column_dimensions[L(2 + j)].width = 11
wr.column_dimensions['P'].width = 14
wr.column_dimensions['Q'].width = 10
DRB = 4
DSZ = 27
DROW = {}
for si, s in enumerate(scen):
    key = s[0]
    r0 = DRB + si * DSZ
    put(wr, f'A{r0}', None, fill=HDR)
    wr[f'A{r0}'] = f'="CENÁRIO {s[2]} — "&TEXT({s[1]},"0")&" vendas/dia na loja madura"'
    wr[f'A{r0}'].font = WF
    for j in range(14):
        put(wr, f'{L(2+j)}{r0}', months[j], MES, HDR, WF)
    put(wr, f'P{r0}', '12 meses (mar–fev)', None, HDR, WF)
    put(wr, f'Q{r0}', '% da venda', None, HDR, WF)
    lines = [
        ('dias', 'Dias de venda'), ('vend', 'Número de vendas'), ('pec', 'Peças vendidas'),
        ('bruta', 'Venda a preço de etiqueta'), ('desc', '(−) Descontos'), ('rec', '(=) FATURAMENTO (o que a cliente paga)'),
        ('das', '(−) Simples Nacional (DAS)'), ('tax', '(−) Taxas de cartão e Pix'), ('liq', '(=) RECEITA LÍQUIDA'),
        ('cmv', '(−) Custo das peças vendidas (CMV)'), ('fre', '(−) Frete e ICMS de entrada das peças'),
        ('lb', '(=) LUCRO BRUTO'), ('com', '(−) Comissões'), ('sac', '(−) Sacolas e embalagens'),
        ('mc', '(=) MARGEM DE CONTRIBUIÇÃO'), ('fol', '(−) Folha: salários, FGTS, 13º e férias'),
        ('out', '(−) Outras despesas fixas'), ('res', '(=) RESULTADO DO MÊS (lucro ou prejuízo)'),
        ('acu', 'Resultado acumulado desde janeiro'), ('ml', 'Margem líquida (resultado ÷ faturamento)'),
        ('aliq', 'Alíquota efetiva do Simples usada (mínimo da aba Premissas ou faixas)'),
    ]
    R = {k: r0 + 1 + i for i, (k, _) in enumerate(lines)}
    for k, lab in lines:
        bold = lab.startswith('(=)') or k in ('res',)
        put(wr, f'A{R[k]}', lab, font=B if bold else None, fill=TOT if bold else None)
    for j in range(14):
        col = L(2 + j)
        cf = L(CFC + j)  # coluna equivalente em Custos fixos
        prev = L(1 + j)
        f = {
            'dias': f'=COUNTIFS(CalMes,{col}${r0},CalAberto,1)',
            'vend': f'=SUMIFS(CalVend_{key},CalMes,{col}${r0})',
            'pec': f'={col}{R["vend"]}*PecasVenda',
            'bruta': f'={col}{R["pec"]}*PrecoMedio',
            'desc': f'=-{col}{R["bruta"]}*Desconto',
            'rec': f'={col}{R["bruta"]}+{col}{R["desc"]}',
            'das': f'=-{col}{R["rec"]}*Aliq_{key}',
            'tax': f'=-{col}{R["rec"]}*TaxaMediaCartao',
            'liq': f'={col}{R["rec"]}+{col}{R["das"]}+{col}{R["tax"]}',
            'cmv': f'=-{col}{R["pec"]}*CustoPeca',
            'fre': f'={col}{R["cmv"]}*CustoEntradaPct',
            'lb': f'={col}{R["liq"]}+{col}{R["cmv"]}+{col}{R["fre"]}',
            'com': f'=-{col}{R["rec"]}*ComissaoDRE',
            'sac': f'=-{col}{R["rec"]}*Sacolas',
            'mc': f'={col}{R["lb"]}+{col}{R["com"]}+{col}{R["sac"]}',
            'fol': f"=-('Custos fixos'!{cf}{CF0}+'Custos fixos'!{cf}{CF0+1}+'Custos fixos'!{cf}{CF0+2}+'Custos fixos'!{cf}{CF_PROV})",
            'out': f"=-SUM('Custos fixos'!{cf}{CF0+3}:{cf}{CF_LAST_CASH})",
            'res': f'={col}{R["mc"]}+{col}{R["fol"]}+{col}{R["out"]}',
            'acu': f'={col}{R["res"]}' if j == 0 else f'={prev}{R["acu"]}+{col}{R["res"]}',
            'ml': f'=IFERROR({col}{R["res"]}/{col}{R["rec"]},0)',
        }
        for k, ff in f.items():
            fmt = INT if k in ('dias', 'vend', 'pec') else (PCT if k == 'ml' else RS)
            put(wr, f'{col}{R[k]}', ff, fmt, TOT if lines[[x[0] for x in lines].index(k)][1].startswith('(=)') or k == 'res' else None)
    for k, _ in lines:
        if k in ('acu', 'ml', 'aliq'):
            continue
        put(wr, f'P{R[k]}', f'=SUM(D{R[k]}:O{R[k]})', INT if k in ('dias', 'vend', 'pec') else RS, TOT, B)
        if k not in ('dias', 'vend', 'pec'):
            put(wr, f'Q{R[k]}', f'=IFERROR(P{R[k]}/P{R["rec"]},0)', PCT)
    put(wr, f'P{R["ml"]}', f'=IFERROR(P{R["res"]}/P{R["rec"]},0)', PCT, TOT, B)
    put(wr, f'B{R["aliq"]}', '=MAX(AliqSimplesMin,' + aliq_formula(f'$P${R["rec"]}')[1:] + ')', PCT2, None, B)
    put(wr, f'C{R["aliq"]}', '← o MAIOR entre 5,7% (Agente 1) e a alíquota pelas faixas da aba Premissas; vale para o ano todo neste cenário', font=NOTE, border=False)
    name(f'Aliq_{key}', f'DRE!$B${R["aliq"]}')
    DROW[key] = R
    rng = f'B{R["res"]}:P{R["res"]}'
    wr.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['0'], fill=RED))
wr.freeze_panes = 'B4'

# ---------------------------------------------------------------- METAS
wm = wb.create_sheet('Metas', 6)
title(wm, 'METAS — quanto precisa vender por dia, por semana e por mês',
      'Ponto de equilíbrio = venda que paga todos os custos (lucro zero). Tudo calculado com as Premissas e os Custos fixos.')
wm.column_dimensions['A'].width = 58
for cc in 'BCDEFGHIJK':
    wm.column_dimensions[cc].width = 14
put(wm, 'A4', '1. PONTO DE EQUILÍBRIO REFEITO (com gerente + vendedora CLT)', font=B, fill=SUB)
pe = [
    ('Custo fixo de um mês cheio (com 13º e férias provisionados)', '=FixoEconMes', RS),
    ('Custo das peças ÷ faturamento (CMV)', '=CMVPct', PCT),
    ('Frete e ICMS de entrada ÷ faturamento', '=CMVPct*CustoEntradaPct', PCT),
    ('Simples Nacional (alíquota do cenário realista)', '=Aliq_Real', PCT),
    ('Taxas de cartão e Pix (média)', '=TaxaMediaCartao', PCT),
    ('Comissões (com DSR e encargos) + sacolas', '=ComissaoDRE+Sacolas', PCT),
    ('MARGEM DE CONTRIBUIÇÃO (o que sobra de cada R$ 100 vendidos para pagar o fixo)', '=1-SUM(B6:B10)', PCT),
    ('PONTO DE EQUILÍBRIO — faturamento por mês', '=B5/B11', RS),
    ('Dias de venda num mês (média de mar/27 a fev/28)', '=AVERAGE(TabDias12)', NUM1),
    ('Ponto de equilíbrio — faturamento por DIA', '=B12/B13', RS),
    ('Ponto de equilíbrio — faturamento por SEMANA', '=B14*DiasSemana', RS),
    ('Ponto de equilíbrio — VENDAS (clientes que compram) por dia', '=B14/TicketLiq', NUM1),
    ('Ponto de equilíbrio — PEÇAS por dia', '=B16*PecasVenda', NUM1),
    ('Referência antiga (nov/2026): ponto de equilíbrio por mês', '=PERef', RS),
    ('Aumento em relação à referência', '=B12/B18-1', PCT),
]
for i, (lab, f, fm) in enumerate(pe):
    rr = 5 + i
    bold = lab.isupper() or lab.startswith('PONTO') or lab.startswith('MARGEM')
    put(wm, f'A{rr}', lab, font=B if bold else None)
    put(wm, f'B{rr}', f, fm, TOT if bold else None, B if bold else None)
name('MC_Pct', 'Metas!$B$11')
name('PE_Mes', 'Metas!$B$12')
name('PE_Dia', 'Metas!$B$14')
name('PE_VendasDia', 'Metas!$B$16')
name('DiasMes', 'Metas!$B$13')

r = 25
put(wm, f'A{r}', '2. METAS DO CENÁRIO REALISTA MÊS A MÊS (já com sazonalidade e rampa de loja nova)', font=B, fill=SUB)
header(wm, r + 1, ['Mês', 'Vendas por dia', 'Peças por dia', 'R$ por dia', 'R$ por semana', 'Dias de venda', 'R$ no mês', 'Equilíbrio no mês', 'Meta ÷ equilíbrio', 'Equilíbrio em vendas/dia'])
mm = [(D(2027, 3, 1), MT_FIRST + 2), (D(2027, 4, 1), MT_FIRST + 3), (D(2027, 5, 1), MT_FIRST + 4), (D(2027, 6, 1), MT_FIRST + 5)]
for i, (m, prow) in enumerate(mm):
    rr = r + 2 + i
    put(wm, f'A{rr}', m, MES)
    put(wm, f'B{rr}', f'=VendasReal*INDEX(TabSaz,MATCH(A{rr},TabMes,0))*INDEX(TabRampa,MATCH(A{rr},TabMes,0))', NUM1, TOT, B)
    put(wm, f'C{rr}', f'=B{rr}*PecasVenda', NUM1, TOT, B)
    put(wm, f'D{rr}', f'=B{rr}*TicketLiq', RS)
    put(wm, f'E{rr}', f'=D{rr}*DiasSemana', RS)
    put(wm, f'F{rr}', f'=COUNTIFS(CalMes,A{rr},CalAberto,1)', INT)
    put(wm, f'G{rr}', f'=D{rr}*F{rr}', RS)
    put(wm, f'H{rr}', f'=PE_Dia*F{rr}', RS)
    put(wm, f'I{rr}', f'=IFERROR(G{rr}/H{rr},0)', PCT)
    put(wm, f'J{rr}', '=PE_VendasDia', NUM1)
put(wm, f'A{r+6}', 'Junho = primeiro mês "normal" (rampa 100%, sazonalidade 1,00).', font=NOTE, border=False)
r = 34
put(wm, f'A{r}', '3. TABELA RÁPIDA POR CENÁRIO (loja madura, mês normal)', font=B, fill=SUB)
header(wm, r + 1, ['Cenário', 'Vendas por dia', 'Peças por dia', 'R$ por dia', 'R$ por semana', 'R$ por mês', 'Acima do equilíbrio?', 'Lucro mensal aprox. (antes de retirada)'])
for i, s in enumerate(scen + [('PE', 'PE_VendasDia', 'EQUILÍBRIO')]):
    rr = r + 2 + i
    put(wm, f'A{rr}', s[2].capitalize())
    put(wm, f'B{rr}', f'={s[1]}', NUM1)
    put(wm, f'C{rr}', f'=B{rr}*PecasVenda', NUM1)
    put(wm, f'D{rr}', f'=B{rr}*TicketLiq', RS)
    put(wm, f'E{rr}', f'=D{rr}*DiasSemana', RS)
    put(wm, f'F{rr}', f'=D{rr}*DiasMes', RS)
    put(wm, f'G{rr}', f'=IF(B{rr}>=PE_VendasDia-0.0001,"sim","NÃO")')
    put(wm, f'H{rr}', f'=F{rr}*MC_Pct-FixoEconMes', RS)
put(wm, f'A{r+7}', 'Lucro aproximado usa a margem de contribuição do cenário realista; o DRE traz o valor exato de cada cenário.', font=NOTE, border=False)
wm.freeze_panes = 'A4'

# ---------------------------------------------------------------- CONTROLE DIARIO
wx = wb.create_sheet('Controle diário de caixa', 7)
title(wx, 'FECHAMENTO DE CAIXA DIÁRIO — preencha as células AZUIS todo dia, no fechamento',
      'Azul = lançamento do dia. Branco = calcula sozinho. Diferença de caixa diferente de zero: contar de novo e anotar o motivo.')
cols = ['Data', 'Dia', 'Troco inicial na gaveta', 'Dinheiro', 'Pix', 'Débito', 'Crédito à vista', 'Crédito parcelado',
        'TOTAL VENDIDO', 'Nº de vendas', 'Nº de peças', 'Ticket médio', 'Peças por venda', 'Despesas pagas com dinheiro da gaveta',
        'Dinheiro que deveria estar na gaveta', 'Dinheiro contado', 'Diferença', 'SEPARAR para conta de estoque', 'Meta do dia (realista)', '% da meta', 'Quem fechou', 'Observação']
header(wx, 4, cols)
widths = [11, 5, 10, 10, 10, 10, 10, 10, 12, 8, 8, 10, 8, 12, 12, 11, 10, 12, 11, 8, 12, 30]
for i, w in enumerate(widths):
    wx.column_dimensions[L(i + 1)].width = w
wx.row_dimensions[4].height = 45
day = D(2027, 2, 27)
ferset = {d for d, _ in fer if d}
X0 = 5
rr = X0
while day <= D(2028, 2, 29):
    if day.weekday() != 6 and day not in ferset:
        put(wx, f'A{rr}', day, DT, BLUE)
        put(wx, f'B{rr}', f'=CHOOSE(WEEKDAY(A{rr},2),"seg","ter","qua","qui","sex","sáb","dom")')
        for cc in 'CDEFGHJKNP':
            put(wx, f'{cc}{rr}', None, RS2 if cc in 'CDEFGHNP' else INT, BLUE)
        put(wx, f'I{rr}', f'=SUM(D{rr}:H{rr})', RS2, None, B)
        put(wx, f'L{rr}', f'=IFERROR(I{rr}/J{rr},"")', RS2)
        put(wx, f'M{rr}', f'=IFERROR(K{rr}/J{rr},"")', NUM2)
        put(wx, f'O{rr}', f'=C{rr}+D{rr}-N{rr}', RS2)
        put(wx, f'Q{rr}', f'=IF(P{rr}="","",P{rr}-O{rr})', RS2)
        put(wx, f'R{rr}', f'=I{rr}*PctSeparar', RS2)
        put(wx, f'S{rr}', f'=SUMIFS(CalRec_Real,CalData,A{rr})', RS)
        put(wx, f'T{rr}', f'=IF(I{rr}=0,"",I{rr}/S{rr})', '0%')
        put(wx, f'U{rr}', None, None, BLUE)
        put(wx, f'V{rr}', None, None, BLUE)
        rr += 1
    day += dt.timedelta(days=1)
XL = rr - 1
wx.conditional_formatting.add(f'Q{X0}:Q{XL}', FormulaRule(formula=[f'AND(ISNUMBER(Q{X0}),ABS(Q{X0})>0.009)'], fill=RED))
wx.conditional_formatting.add(f'T{X0}:T{XL}', FormulaRule(formula=[f'AND(ISNUMBER(T{X0}),T{X0}<1)'], fill=ORA))
wx.freeze_panes = 'C5'
XR = lambda c: f"'Controle diário de caixa'!${c}${X0}:${c}${XL}"

# ---------------------------------------------------------------- SEMANAL
wsv = wb.create_sheet('Semanal de vendas', 8)
title(wsv, 'PLANILHA SEMANAL — vendas, ticket médio, peças por venda e margem (preenche sozinha a partir do controle diário)',
      'Toda segunda-feira, olhe a semana anterior: está acima do equilíbrio? Bateu a meta? Separou o dinheiro do estoque?')
hd = ['Semana nº', 'Início', 'Fim', 'Faturamento', 'Nº de vendas', 'Nº de peças', 'Ticket médio', 'Peças por venda',
      'Custo das peças vendidas (com frete/ICMS)', 'Margem bruta %', 'Meta da semana (realista)', '% da meta', 'Equilíbrio da semana', 'Situação',
      'A separar para estoque', 'Separado de fato (lançar)', 'Diferença']
header(wsv, 4, hd)
for i, w in enumerate([8, 10, 10, 12, 9, 9, 10, 9, 14, 9, 12, 8, 12, 26, 12, 12, 11]):
    wsv.column_dimensions[L(i + 1)].width = w
wsv.row_dimensions[4].height = 45
for i in range(53):
    rr = 5 + i
    put(wsv, f'A{rr}', 8 + i, INT)
    put(wsv, f'B{rr}', f'=DataInicio+7*(A{rr}-1)', DTS)
    put(wsv, f'C{rr}', f'=B{rr}+6', DTS)
    put(wsv, f'D{rr}', f'=SUMIFS({XR("I")},{XR("A")},">="&B{rr},{XR("A")},"<="&C{rr})', RS)
    put(wsv, f'E{rr}', f'=SUMIFS({XR("J")},{XR("A")},">="&B{rr},{XR("A")},"<="&C{rr})', INT)
    put(wsv, f'F{rr}', f'=SUMIFS({XR("K")},{XR("A")},">="&B{rr},{XR("A")},"<="&C{rr})', INT)
    put(wsv, f'G{rr}', f'=IFERROR(D{rr}/E{rr},"")', RS2)
    put(wsv, f'H{rr}', f'=IFERROR(F{rr}/E{rr},"")', NUM2)
    put(wsv, f'I{rr}', f'=F{rr}*CustoPeca*(1+CustoEntradaPct)', RS)
    put(wsv, f'J{rr}', f'=IFERROR((D{rr}-I{rr})/D{rr},"")', PCT)
    put(wsv, f'K{rr}', f'=SUMIFS(CalRec_Real,CalSemana,A{rr})', RS)
    put(wsv, f'L{rr}', f'=IF(D{rr}=0,"",D{rr}/K{rr})', '0%')
    put(wsv, f'M{rr}', f'=PE_Dia*SUMIFS(CalAberto,CalSemana,A{rr})', RS)
    put(wsv, f'N{rr}', f'=IF(D{rr}=0,"",IF(D{rr}<M{rr},"ABAIXO DO EQUILÍBRIO",IF(D{rr}<K{rr},"acima do equilíbrio, abaixo da meta","na meta")))')
    put(wsv, f'O{rr}', f'=SUMIFS({XR("R")},{XR("A")},">="&B{rr},{XR("A")},"<="&C{rr})', RS)
    put(wsv, f'P{rr}', None, RS, BLUE)
    put(wsv, f'Q{rr}', f'=IF(P{rr}="","",P{rr}-O{rr})', RS)
wsv.conditional_formatting.add('N5:N57', FormulaRule(formula=['LEFT(N5,6)="ABAIXO"'], fill=RED))
wsv.freeze_panes = 'D5'

# ---------------------------------------------------------------- CONTAS
wq = wb.create_sheet('Contas a pagar e receber', 9)
title(wq, 'CONTAS A PAGAR, CONTAS A RECEBER, CONTA DE ESTOQUE E REGRA DE RETIRADA DO DONO',
      'Azul = lançar. Toda segunda-feira: ver o que vence em 7 dias e conferir se o dinheiro na conta cobre.')
for i, w in enumerate([12, 40, 22, 16, 12, 8, 12, 10, 3, 12, 22, 12, 12, 8, 12, 10, 10]):
    wq.column_dimensions[L(i + 1)].width = w
put(wq, 'A4', 'CONTAS A PAGAR', font=B, fill=SUB)
header(wq, 5, ['Vencimento', 'Descrição', 'Fornecedor / credor', 'Categoria', 'Valor', 'Pago? (S/N)', 'Data do pagamento', 'Dias para vencer'])
ex = [(D(2027, 3, 6), 'Salários de fevereiro (gerente + vendedora)', 'Equipe', 'Folha'),
      (D(2027, 3, 10), 'Energia de fevereiro', 'Enel', 'Contas fixas'),
      (D(2027, 3, 10), 'Contador — fevereiro', 'Contador', 'Contas fixas'),
      (D(2027, 3, 20), 'FGTS de fevereiro', 'Caixa / FGTS Digital', 'Folha'),
      (D(2027, 3, 22), 'DAS de fevereiro (1 dia de venda; dia 20 cai no sábado)', 'Receita Federal', 'Impostos'),
      (D(2027, 4, 6), 'Salários + comissões de março', 'Equipe', 'Folha'),
      (D(2027, 4, 20), 'DAS de março', 'Receita Federal', 'Impostos')]
for i in range(60):
    rr = 6 + i
    if i < len(ex):
        put(wq, f'A{rr}', ex[i][0], DT, BLUE)
        put(wq, f'B{rr}', ex[i][1], None, BLUE)
        put(wq, f'C{rr}', ex[i][2], None, BLUE)
        put(wq, f'D{rr}', ex[i][3], None, BLUE)
        put(wq, f'F{rr}', 'N', None, BLUE)
    else:
        for cc in 'ABCDF':
            put(wq, f'{cc}{rr}', None, DT if cc == 'A' else None, BLUE)
    put(wq, f'E{rr}', None, RS2, BLUE)
    put(wq, f'G{rr}', None, DT, BLUE)
    put(wq, f'H{rr}', f'=IF(OR(A{rr}="",F{rr}="S"),"",A{rr}-TODAY())', INT)
wq.conditional_formatting.add('H6:H65', FormulaRule(formula=['AND(ISNUMBER(H6),H6<0)'], fill=RED))
wq.conditional_formatting.add('H6:H65', FormulaRule(formula=['AND(ISNUMBER(H6),H6>=0,H6<=7)'], fill=ORA))
dv = DataValidation(type='list', formula1='"S,N"', allow_blank=True)
wq.add_data_validation(dv)
dv.add('F6:F65')
put(wq, 'J4', 'RESUMO', font=B, fill=SUB)
put(wq, 'J5', 'A pagar: total em aberto'); put(wq, 'L5', '=SUMIFS(E6:E65,F6:F65,"<>S")', RS)
put(wq, 'J6', 'A pagar: atrasado'); put(wq, 'L6', '=SUMIFS(E6:E65,F6:F65,"<>S",A6:A65,"<"&TODAY())', RS)
put(wq, 'J7', 'A pagar: próximos 7 dias'); put(wq, 'L7', '=SUMIFS(E6:E65,F6:F65,"<>S",A6:A65,">="&TODAY(),A6:A65,"<="&TODAY()+7)', RS)
put(wq, 'J8', 'A pagar: próximos 30 dias'); put(wq, 'L8', '=SUMIFS(E6:E65,F6:F65,"<>S",A6:A65,">="&TODAY(),A6:A65,"<="&TODAY()+30)', RS)
put(wq, 'J9', 'A receber: próximos 30 dias'); put(wq, 'L9', '=SUMIFS(F71:F130,G71:G130,"<>S",A71:A130,">="&TODAY(),A71:A130,"<="&TODAY()+30)', RS)
put(wq, 'A68', 'CONTAS A RECEBER (cartão: anote o que a maquininha mostra como "a receber")', font=B, fill=SUB)
header(wq, 70, ['Data prevista', 'Origem (débito, crédito 1x, parcela 2 de 4...)', 'Data da venda', 'Valor bruto', 'Taxa %', 'Valor líquido', 'Recebido? (S/N)'])
for i in range(60):
    rr = 71 + i
    put(wq, f'A{rr}', None, DT, BLUE); put(wq, f'B{rr}', None, None, BLUE); put(wq, f'C{rr}', None, DT, BLUE)
    put(wq, f'D{rr}', None, RS2, BLUE); put(wq, f'E{rr}', None, PCT2, BLUE)
    put(wq, f'F{rr}', f'=IF(D{rr}="","",D{rr}*(1-E{rr}))', RS2); put(wq, f'G{rr}', None, None, BLUE)
dv.add('G71:G130')
# conta de estoque
put(wq, 'J12', 'CONTA DE ESTOQUE (conta bancária separada só para comprar mercadoria)', font=B, fill=SUB)
header(wq, 13, ['Semana nº', 'Separado (planilha semanal)', 'Reposição paga (lançar)', 'Saldo da conta de estoque'], col=10)
for i in range(30):
    rr = 14 + i
    put(wq, f'J{rr}', 8 + i, INT)
    put(wq, f'K{rr}', f"=IFERROR(INDEX('Semanal de vendas'!$P$5:$P$57,MATCH(J{rr},'Semanal de vendas'!$A$5:$A$57,0)),0)", RS)
    put(wq, f'L{rr}', None, RS, BLUE)
    put(wq, f'M{rr}', f'=K{rr}-L{rr}' if i == 0 else f'=M{rr-1}+K{rr}-L{rr}', RS)
# regra de retirada
put(wq, 'O4', 'REGRA DE RETIRADA DO DONO — quanto posso tirar este mês?', font=B, fill=SUB)
rl = [('Meses completos de loja aberta', None, INT, BLUE),
      ('Lucro do mês anterior (DRE real, depois do contador)', None, RS, BLUE),
      ('Saldo hoje na conta movimento (SEM a conta de estoque)', None, RS, BLUE),
      ('Contas a pagar nos próximos 30 dias', '=L8', RS, None),
      ('Colchão de segurança', '=Colchao', RS, None),
      ('% máximo do lucro que pode ser retirado', '=PctRetirada', PCT, None),
      ('Meses mínimos sem retirada', '=MesesSemRetirada', INT, None),
      ('PODE RETIRAR ATÉ', '=IF(OR(P5="",P5<P11,P6<=0),0,MAX(0,MIN(P6*P10,P7-P8-P9)))', RS, TOT)]
for i, (lab, f, fm, fill) in enumerate(rl):
    put(wq, f'O{5+i}', lab, font=B if lab.startswith('PODE') else None, wrap=True)
    put(wq, f'P{5+i}', f, fm, fill, B if lab.startswith('PODE') else None)
wq.column_dimensions['O'].width = 44
wq.column_dimensions['P'].width = 14
put(wq, 'O14', 'Regra: só retira depois de 3 meses abertos, se o mês anterior deu lucro, no máximo 50% desse lucro, e nunca deixando a conta abaixo de (contas de 30 dias + colchão). Nunca tire da conta de estoque.', wrap=True)
wq.row_dimensions[14].height = 75

# ---------------------------------------------------------------- ANTECIPACAO
wa = wb.create_sheet('Antecipação', 10)
title(wa, 'ANTECIPAÇÃO DE RECEBÍVEIS E COMPARAÇÃO DE MAQUININHAS',
      'Antecipar = pedir para a maquininha pagar hoje as parcelas que cairiam nos próximos meses, pagando juros. Use só para tapar um buraco que o fluxo mostrou.')
wa.column_dimensions['A'].width = 52
for cc in 'BCDEFGHIJ':
    wa.column_dimensions[cc].width = 13
put(wa, 'A4', '1. CALCULADORA: quanto custa antecipar uma venda parcelada', font=B, fill=SUB)
calc = [('Valor da venda no cartão parcelado', 500, RS2, YEL), ('Número de parcelas', '=NParcelas', INT, None),
        ('Taxa do parcelado (MDR)', '=TaxaParcelado', PCT2, None), ('Taxa de antecipação por mês', '=TaxaAntecipMes', PCT2, None),
        ('SEM ANTECIPAR: total que cai na conta (em parcelas)', '=B5*(1-B7)', RS2, None),
        ('SEM ANTECIPAR: valor de cada parcela', '=B9/B6', RS2, None),
        ('SEM ANTECIPAR: prazo médio para receber (dias)', '=DiasParcela*(B6+1)/2', NUM1, None),
        ('ANTECIPANDO: custo da antecipação', '=B9*B8*(B6+1)/2', RS2, None),
        ('ANTECIPANDO: cai na conta amanhã', '=B9-B12', RS2, TOT),
        ('Custo da antecipação em % da venda', '=B12/B5', PCT2, None),
        ('Custo total (taxa + antecipação) em % da venda', '=(B5-B13)/B5', PCT2, TOT)]
for i, (lab, f, fm, fill) in enumerate(calc):
    put(wa, f'A{5+i}', lab, font=B if fill == TOT else None)
    put(wa, f'B{5+i}', f, fm, fill)
put(wa, 'A17', '2. COMPARAR COM OUTRAS FONTES DE DINHEIRO (custo ao mês)', font=B, fill=SUB)
header(wa, 18, ['Fonte', 'Custo ao mês', 'Fonte da taxa'])
alt = [('Antecipação na maquininha', '=TaxaAntecipMes', 'PESQUISADO (calculadorabrasil, jun/2026)'),
       ('Capital de giro de banco (BNB, Caixa, BB, Sicredi/Sicoob)', 0.025, 'ESTIMATIVA — pedir proposta no banco'),
       ('Cheque especial / rotativo do cartão PJ', 0.08, 'ESTIMATIVA — NUNCA usar'),
       ('Aporte do dono (dinheiro pessoal vira capital)', 0, 'Sem juros, mas é dinheiro que deixa de render')]
for i, (a, b, c) in enumerate(alt):
    put(wa, f'A{19+i}', a)
    put(wa, f'B{19+i}', b, PCT2, None if isinstance(b, str) else YEL)
    put(wa, f'C{19+i}', c)
put(wa, 'A24', 'Regra: antecipe só quando (1) o fluxo mostrar saldo abaixo do colchão, (2) for para pagar reposição que já está vendendo ou folha/imposto, e (3) a taxa for menor que a do banco. Nunca antecipe para fazer retirada.', wrap=True)
wa.merge_cells('A24:H24')
wa.row_dimensions[24].height = 45
put(wa, 'A26', '3. MAQUININHAS — taxas publicadas "a partir de" (PESQUISADO: iDinheiro, 23/11/2026, levantado pelo Agente 7; Ton 2x–6x: Calculadora Brasil, jun/2026). Conferir na proposta antes de assinar.', font=B, fill=SUB)
header(wa, 27, ['Operadora', 'Preço da máquina', 'Pix', 'Débito', 'Crédito à vista', 'Parcelado 2x–5x (proposta; vazio = estimado)', 'Crédito 12x', 'Parcelado usado na conta', 'Custo por mês na loja (realista, mês normal)', 'Posição (1 = mais barata)'])
maq = [('InfiniteSmart (InfinitePay, só CNPJ)', 199, 0, .0075, .0269, None, .0899), ('Ton T3 (Stone)', 108, 0, .0119, .0285, .0499, .1151),
       ('Stone Smart (R$ 39,90/mês; grátis > R$ 30 mil/mês)', 0, 0, .0074, .0299, None, .1151), ('PagBank Moderninha ProFit', 83.88, .0035, .0123, .0292, None, .1236),
       ('Mercado Pago Point Pro 3', 109.90, .0049, .0125, .0308, None, .1189), ('SumUp Smart', 190.80, 0, .0099, .0319, None, .0999),
       ('Cielo Smart', 238.80, 0, .0119, .0345, None, .1479), ('Banco da conta PJ (pedir proposta)', None, None, None, None, None, None)]
for i, m in enumerate(maq):
    rr = 28 + i
    put(wa, f'A{rr}', m[0])
    put(wa, f'B{rr}', m[1], RS2, YEL)
    for k in range(5):
        put(wa, f'{L(3+k)}{rr}', m[2 + k], PCT2, YEL)
    put(wa, f'H{rr}', f'=IF(E{rr}="","",IF(F{rr}="",E{rr}+(G{rr}-E{rr})*(NParcelas-1)/11,F{rr}))', PCT2)
    put(wa, f'I{rr}', f"=IF(E{rr}=\"\",\"\",Metas!$F$37*(PctPix*C{rr}+PctDebito*D{rr}+PctCredVista*E{rr}+PctParcelado*H{rr}))", RS)
    put(wa, f'J{rr}', f'=IF(I{rr}="","",RANK(I{rr},$I$28:$I$35,1))', INT)
wa.column_dimensions['A'].width = 52
put(wa, 'A37', 'Coluna H: quando a empresa não publica o 2x–5x, a planilha estima por interpolação entre o à vista e o 12x. A InfinitePay costuma pagar tudo no mesmo dia (a "antecipação" já está na taxa): compare o custo total, não só a taxa.', font=NOTE, border=False)
put(wa, 'A38', 'Até sex 05/02 (Agente 7), peça proposta por escrito a 3 empresas e pergunte: (1) taxa de cada parcela 2x a 5x; (2) prazo de recebimento sem antecipar; (3) antecipação automática é opcional?; (4) aluguel ou compra da máquina; (5) Pix na maquininha tem taxa?; (6) recebe na conta de qual banco?', wrap=True)
wa.merge_cells('A38:J38')
wa.row_dimensions[38].height = 45

# ---------------------------------------------------------------- INDICADORES
wn = wb.create_sheet('Indicadores', 11)
title(wn, 'INDICADORES — o painel do dono: fórmula, meta e sinal de alerta',
      'Coluna "Projetado": o que o plano espera no cenário realista. Compare todo mês com o seu número real (coluna azul).')
for cc, w in zip('ABCDEFG', [28, 46, 22, 26, 16, 16, 14]):
    wn.column_dimensions[cc].width = w
header(wn, 4, ['Indicador', 'Fórmula (como calcular)', 'Meta', 'Sinal de alerta', 'Projetado: jun/27 (realista)', 'Projetado: 12 meses (realista)', 'Seu número real (lançar)'])
R = DROW['Real']
jc = L(2 + 5)  # jun/27 no DRE (coluna G)
ind = [
    ('Margem bruta', '(faturamento − custo das peças com frete/ICMS) ÷ faturamento', '≥ 51%', '< 48%: desconto demais ou compra cara',
     f'=(DRE!{jc}{R["rec"]}+DRE!{jc}{R["cmv"]}+DRE!{jc}{R["fre"]})/DRE!{jc}{R["rec"]}', f'=(DRE!P{R["rec"]}+DRE!P{R["cmv"]}+DRE!P{R["fre"]})/DRE!P{R["rec"]}', PCT),
    ('CMV (custo das peças vendidas)', 'custo das peças vendidas (com frete e ICMS) ÷ faturamento', '≤ 49%', '> 52%', f'=-(DRE!{jc}{R["cmv"]}+DRE!{jc}{R["fre"]})/DRE!{jc}{R["rec"]}', f'=-(DRE!P{R["cmv"]}+DRE!P{R["fre"]})/DRE!P{R["rec"]}', PCT),
    ('Markup praticado (etiqueta)', 'preço de etiqueta ÷ custo final da peça (com frete e ICMS)', '2,3 a 2,5 (Agente 4)', '< 2,0 (mínimo do Agente 4)', f'=-DRE!{jc}{R["bruta"]}/(DRE!{jc}{R["cmv"]}+DRE!{jc}{R["fre"]})', f'=-DRE!P{R["bruta"]}/(DRE!P{R["cmv"]}+DRE!P{R["fre"]})', NUM2),
    ('Giro do estoque', 'custo das peças vendidas no ano ÷ estoque médio a custo', '≥ 5 vezes/ano', '< 3,5 vezes/ano', f'=-DRE!{jc}{R["cmv"]}*12/EstoqueInicial', f'=-DRE!P{R["cmv"]}/EstoqueInicial', NUM1),
    ('Dias de estoque (cobertura)', 'estoque a custo ÷ custo vendido por dia', '≤ 75 dias', '> 100 dias: peça parada, liquidar', f'=EstoqueInicial/(-DRE!{jc}{R["cmv"]}/30)', f'=EstoqueInicial/(-DRE!P{R["cmv"]}/365)', INT),
    ('Ticket médio', 'faturamento ÷ número de vendas', '≥ ticket da premissa', '< 90% da premissa', f'=DRE!{jc}{R["rec"]}/DRE!{jc}{R["vend"]}', f'=DRE!P{R["rec"]}/DRE!P{R["vend"]}', RS2),
    ('Peças por venda (PA)', 'peças vendidas ÷ número de vendas', '≥ 1,8', '< 1,5: equipe não está oferecendo a 2ª peça', f'=DRE!{jc}{R["pec"]}/DRE!{jc}{R["vend"]}', f'=DRE!P{R["pec"]}/DRE!P{R["vend"]}', NUM2),
    ('Vendas por m² (por mês)', 'faturamento do mês ÷ área de vendas (129 m²)', '≥ equilíbrio ÷ m²', '< equilíbrio ÷ m²', f'=DRE!{jc}{R["rec"]}/AreaVendas', f'=DRE!P{R["rec"]}/12/AreaVendas', RS),
    ('Ponto de equilíbrio', 'custo fixo ÷ margem de contribuição %', 'vender acima dele todo mês', 'mês abaixo do equilíbrio', '=PE_Mes', '=PE_Mes*12', RS),
    ('Ponto de equilíbrio em vendas/dia', 'equilíbrio por dia ÷ ticket médio', 'vendas/dia acima dele', '2 semanas seguidas abaixo', '=PE_VendasDia', '=PE_VendasDia', NUM1),
    ('Saldo mínimo de caixa', 'menor saldo da conta no fluxo semanal', '≥ colchão (R$ 10 mil)', '< colchão: alerta; < 0: falta caixa', '=MinCaixa22_Real', '=MinCaixa22_Real', RS),
    ('Margem líquida', 'resultado ÷ faturamento', '≥ 8%', '< 0 por 2 meses', f'=DRE!{jc}{R["ml"]}', f'=DRE!P{R["ml"]}', PCT),
]
for i, row in enumerate(ind):
    rr = 5 + i
    for k, v in enumerate(row[:6]):
        put(wn, f'{L(1+k)}{rr}', v, row[6] if k >= 4 else None, wrap=k < 4)
    put(wn, f'G{rr}', None, row[6], BLUE)
    wn.row_dimensions[rr].height = 32

# ---------------------------------------------------------------- O QUE MUDOU
wv = wb.create_sheet('O que mudou', 1)
title(wv, 'O QUE MUDOU DA 1ª RODADA (10/12) PARA O FECHAMENTO (11/12/2026)',
      'Coluna B = número da 1ª rodada (fixo, só para comparar). Coluna C = número de agora (fórmula: muda se você mexer nas premissas).')
for cc, w in zip('ABCDE', [52, 16, 16, 14, 80]):
    wv.column_dimensions[cc].width = w
header(wv, 4, ['Número', '1ª rodada', 'Fechamento', 'Diferença', 'Por que mudou'])
RD = DROW['Real']
mud = [
    ('Investimento total (versão usada)', 121115, '=InvTotal', RS, 'Valores reais dos agentes: marcenaria de R$ 20 mil + itens fora dela, splits, TI do Agente 7, WC e vão da vitrine, marketing + feed (R$ 5 mil), legalização no topo da faixa.'),
    ('Investimento total SEM cortes', 121115, '=InvSemCortes', RS, 'Passa do teto de R$ 150 mil. Os cortes da coluna E da aba Investimento trazem para baixo do teto.'),
    ('Investimento total COM cortes', 121115, '=InvComCortes', RS, 'Plano B da vitrine, notebook do dono, nobreak/cofre em abril, cortes do marketing (Agente 6), manequim plus → busto, trilho em promoção, decoração e copa menores.'),
    ('Dinheiro que precisa entrar na empresa', 120000, '=AporteInicial+AporteExtra', RS, 'Com R$ 120 mil o caixa fica negativo em março (sem cortes) ou em abril (com cortes). São precisos os R$ 150 mil.'),
    ('Custo fixo de um mês cheio (com 13º e férias)', 8432, '=FixoEconMes', RS, 'Energia de R$ 1.010 (Agente 2), tecnologia do Agente 7, reforço de maio fica fora do mês de referência (jun).'),
    ('Ticket médio que entra (após desconto)', 153.01, '=TicketLiq', RS2, 'Preço médio de R$ 97,05 (Agente 4) em vez de R$ 92,40.'),
    ('Custo das peças ÷ faturamento (CMV, sem frete e ICMS)', 0.4607, '=CMVPct', PCT, 'Custo médio de R$ 37,67 e preço de R$ 97,05 (Agente 4).'),
    ('Frete + ICMS sobre o custo das peças', 0.1115, '=CustoEntradaPct', PCT, 'ICMS Antecipado de 16,25% (teto do Agente 1) em vez de 13%.'),
    ('Taxa média de cartão e Pix', 0.0277, '=TaxaMediaCartao', PCT2, 'Taxas e mix de pagamento do Agente 7 (Pix 0%).'),
    ('Alíquota do Simples (realista)', 0.0549, '=Aliq_Real', PCT2, 'Mínimo de 5,7% do Agente 1.'),
    ('Margem de contribuição', 0.3754, '=MC_Pct', PCT, 'Preço maior e taxa de cartão menor compensam o ICMS maior e a comissão com DSR.'),
    ('Ponto de equilíbrio por mês', 22464, '=PE_Mes', RS, ''),
    ('Ponto de equilíbrio em vendas por dia', 5.8, '=PE_VendasDia', NUM1, ''),
    ('% de cada venda para a conta de estoque', 0.512, '=PctSeparar', PCT, 'CMV menor (preço maior).'),
    ('Saldo mínimo nos 90 dias — pessimista', 28169, '=MinCaixa90_Pess', RS, 'Gastos maiores; compensados pelo aporte de R$ 150 mil.'),
    ('Saldo mínimo até 06/06 — pessimista', 14798, '=MinCaixa22_Pess', RS, 'Inclui O/I e a compra do Dia das Mães (Agente 4).'),
    ('Saldo mínimo até 06/06 — realista', 19317, '=MinCaixa22_Real', RS, ''),
    ('Resultado em 12 meses (mar/27–fev/28) — realista', 22204, f'=DRE!P{RD["res"]}', RS, 'Margem melhor; custo fixo um pouco maior.'),
    ('Gerente começa em', '01/02/2027', '01/02/2027', None, 'Decisão do dono (resposta 17). O Agente 7 sugeria 25/01; o dono faz sozinho a Viagem 1 de 28/01.'),
]
for i, (lab, v1, f, fm, why) in enumerate(mud):
    rr = 5 + i
    put(wv, f'A{rr}', lab)
    put(wv, f'B{rr}', v1, fm)
    put(wv, f'C{rr}', f, fm, None, B)
    put(wv, f'D{rr}', f'=IFERROR(C{rr}-B{rr},"")' if fm else '', fm)
    put(wv, f'E{rr}', why, wrap=True)

# ---------------------------------------------------------------- LEIA-ME
ws0.column_dimensions['A'].width = 30
ws0.column_dimensions['B'].width = 110
title(ws0, 'PLANO FINANCEIRO FINAL — ALMA FEMININA BOUTIQUE, CANINDÉ (Agente 5 · Fechamento · 11/12/2026)',
      'Planilha com fórmulas. Mude só as células AMARELAS (premissas) e as AZUIS (lançamentos do dia a dia).')
put(ws0, 'A4', 'Cor', font=B, fill=SUB); put(ws0, 'B4', 'Significado', font=B, fill=SUB)
put(ws0, 'A5', 'Amarelo', fill=YEL); put(ws0, 'B5', 'Premissa: número que você pode mudar. Tudo o resto se recalcula.')
put(ws0, 'A6', 'Azul', fill=BLUE); put(ws0, 'B6', 'Lançamento: você preenche no dia a dia (caixa, contas, número real).')
put(ws0, 'A7', 'Verde', fill=TOT); put(ws0, 'B7', 'Total ou resultado importante.')
put(ws0, 'A8', 'Vermelho/laranja', fill=RED); put(ws0, 'B8', 'Alerta: caixa negativo ou abaixo do colchão; venda abaixo do equilíbrio.')
guide = [('O que mudou', 'Comparação da 1ª rodada com o fechamento: o que mudou e por quê.'),
         ('Premissas', 'Todas as hipóteses: vendas por dia, preço, custo, taxas, prazos, sazonalidade, feriados, Simples.'),
         ('Investimento', 'Quanto custa abrir a loja, por grupo, comparado com o plano de nov/2026 e com os R$ 120–150 mil.'),
         ('Desembolso semanal', 'O que sai da conta em cada semana, de 04/01 a 06/06, e o saldo de cada cenário.'),
         ('Fluxo de caixa 3 cenários', 'Entradas e saídas semana a semana nos cenários de 4, 7 e 11 vendas/dia. Resumo com o saldo mínimo.'),
         ('DRE', 'Lucro ou prejuízo de cada mês (jan/27 a fev/28) nos 3 cenários.'),
         ('Metas', 'Ponto de equilíbrio refeito e metas por dia, semana e mês, em R$, vendas e peças.'),
         ('Controle diário de caixa', 'Fechamento do caixa de cada dia (dinheiro, Pix, débito, crédito) e quanto separar para o estoque.'),
         ('Semanal de vendas', 'Resumo da semana: faturamento, ticket, peças por venda, margem, meta e equilíbrio.'),
         ('Contas a pagar e receber', 'Contas, recebíveis do cartão, conta de estoque e a calculadora de retirada do dono.'),
         ('Antecipação', 'Quanto custa antecipar o parcelado e comparação das maquininhas.'),
         ('Indicadores', 'Margem, CMV, markup, giro, dias de estoque, ticket, vendas/m², equilíbrio e saldo mínimo.'),
         ('Custos fixos', 'Salários, contas e quando cada uma começa e é paga.'),
         ('Calendário', 'Aba de apoio (dia a dia). Não precisa mexer.')]
put(ws0, 'A10', 'Aba', font=B, fill=SUB); put(ws0, 'B10', 'Para que serve', font=B, fill=SUB)
for i, (a, b) in enumerate(guide):
    put(ws0, f'A{11+i}', a); put(ws0, f'B{11+i}', b)
put(ws0, 'A26', 'Regra de ouro', font=B)
put(ws0, 'B26', '="Dinheiro da loja em conta PJ; dinheiro pessoal fora. Retirada só pela regra da aba Contas. "&TEXT(PctSeparar,"0%")&" de cada venda (aba Premissas) vai para a conta de estoque."', wrap=True)

wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
print('ok', OUT)
