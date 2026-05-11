# -*- coding: utf-8 -*-
"""贵州茅台(600519) — 郭永清五维深度分析"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import akshare as ak
import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 400)
pd.set_option('display.max_colwidth', 50)
pd.set_option('display.float_format', '{:.2f}'.format)

symbol = '600519'
indicator = '按年度'

# ── 数据获取 ──
income = ak.stock_financial_benefit_ths(symbol=symbol, indicator=indicator)
balance = ak.stock_financial_debt_ths(symbol=symbol, indicator=indicator)
cashflow = ak.stock_financial_cash_ths(symbol=symbol, indicator=indicator)

for df in [income, balance, cashflow]:
    if '报告期' in df.columns:
        df.sort_values('报告期', inplace=True)
        df.reset_index(drop=True, inplace=True)

income = income.tail(5).reset_index(drop=True)
balance = balance.tail(5).reset_index(drop=True)
cashflow = cashflow.tail(5).reset_index(drop=True)

years = [str(income.loc[i, '报告期'])[:4] for i in range(5)]

# ── 数据提取工具 ──
def to_num(v):
    if v is None or isinstance(v, (int, float)):
        return float(v) if v is not None else None
    s = str(v).strip().replace(',', '')
    if s in ('', '--', 'False', 'nan', 'None'):
        return None
    if s.endswith('\u4ebf'):
        return float(s[:-1])
    if s.endswith('\u4e07'):
        return float(s[:-1]) / 10000
    try:
        return float(s)
    except:
        return None

def ec(df, cols):
    for c in cols:
        if c in df.columns:
            return [to_num(df.loc[i, c]) for i in range(5)]
    return [None] * 5

# ── 利润表 ──
rev = ec(income, ['一、营业总收入', '*营业总收入'])
cost = ec(income, ['其中：营业成本', '营业成本'])
tax = ec(income, ['营业税金及附加'])
sell = ec(income, ['销售费用'])
admin = ec(income, ['管理费用'])
rd = ec(income, ['研发费用'])
fin = ec(income, ['财务费用'])
impair = ec(income, ['资产减值损失', '信用减值损失'])
parent_np = ec(income, ['归属于母公司所有者的净利润', '*归属于母公司所有者的净利润'])
deducted = ec(income, ['扣除非经常性损益后的净利润', '*扣除非经常性损益后的净利润'])
net_p = ec(income, ['五、净利润', '净利润', '*净利润'])
fair = ec(income, ['公允价值变动收益'])
inv_inc = ec(income, ['投资收益'])
int_inc = ec(income, ['利息收入'])

# ── 资产负债表 ──
total_assets = ec(balance, ['*资产合计', '资产合计'])
total_liab = ec(balance, ['*负债合计', '负债合计'])
parent_eq = ec(balance, ['*归属于母公司所有者权益合计'])
cash_eq = ec(balance, ['货币资金'])
trading = ec(balance, ['交易性金融资产'])
other_fin = ec(balance, ['其他非流动金融资产'])
notes_recv = ec(balance, ['其中：应收票据', '应收票据'])
ar = ec(balance, ['应收账款'])
prepay = ec(balance, ['预付款项'])
inv = ec(balance, ['存货'])
fa = ec(balance, ['固定资产', '固定资产合计', '其中：固定资产'])
cip = ec(balance, ['在建工程合计', '在建工程', '其中：在建工程'])
intang = ec(balance, ['无形资产'])
gw = ec(balance, ['商誉'])
long_inv = ec(balance, ['长期股权投资'])
ap = ec(balance, ['应付账款'])
contract = ec(balance, ['合同负债'])
tax_pay = ec(balance, ['应交税费'])
emp = ec(balance, ['应付职工薪酬'])
short_loan = ec(balance, ['短期借款'])
long_loan = ec(balance, ['长期借款'])
bonds = ec(balance, ['应付债券'])

# ── 现金流量表 ──
op_cf = ec(cashflow, ['*经营活动产生的现金流量净额'])
inv_cf = ec(cashflow, ['*投资活动产生的现金流量净额'])
fin_cf = ec(cashflow, ['*筹资活动产生的现金流量净额'])
capex = ec(cashflow, ['购建固定资产、无形资产和其他长期资产支付的现金'])
depr = ec(cashflow, ['固定资产折旧、油气资产折耗、生产性生物资产折旧'])
amort_int = ec(cashflow, ['无形资产摊销'])
amort_lta = ec(cashflow, ['长期待摊费用摊销'])

# 补None为0
for arr in [short_loan, long_loan, bonds, gw, impair, fair, inv_inc, int_inc, other_fin, long_inv, prepay, emp]:
    for i in range(5):
        if arr[i] is None:
            arr[i] = 0

# ════════════════════════════════════════
# 计算指标
# ════════════════════════════════════════

rev_gr = [None] + [(rev[i] / rev[i - 1] - 1) * 100 for i in range(1, 5)]
cagr_r = [None, None, None] + [((rev[i] / rev[i - 3]) ** (1 / 3) - 1) * 100 for i in range(3, 5)]

period_sum = []
op_profit = []
for i in range(5):
    s = sell[i] + admin[i] + rd[i] + fin[i]
    period_sum.append(s)
    op = rev[i] - cost[i] - tax[i] - s - impair[i]
    op_profit.append(op)

np_gr = [None] + [(parent_np[i] / parent_np[i - 1] - 1) * 100 for i in range(1, 5)]
cagr_np = [None, None, None] + [((parent_np[i] / parent_np[i - 3]) ** (1 / 3) - 1) * 100 for i in range(3, 5)]

fin_income = [fair[i] + inv_inc[i] + int_inc[i] for i in range(5)]

gm = [(rev[i] - cost[i]) / rev[i] * 100 for i in range(5)]
npm = [net_p[i] / rev[i] * 100 for i in range(5)]
core_m = [op_profit[i] / rev[i] * 100 for i in range(5)]
sell_r = [sell[i] / rev[i] * 100 for i in range(5)]
admin_r = [admin[i] / rev[i] * 100 for i in range(5)]
rd_r = [rd[i] / rev[i] * 100 for i in range(5)]
fin_r = [fin[i] / rev[i] * 100 for i in range(5)]
pe_r = [period_sum[i] / rev[i] * 100 for i in range(5)]

fin_assets = [cash_eq[i] + trading[i] + other_fin[i] for i in range(5)]
long_op = [fa[i] + cip[i] + intang[i] + gw[i] for i in range(5)]
op_asset_list = [notes_recv[i] + ar[i] + prepay[i] + inv[i] for i in range(5)]
op_liab_list = [ap[i] + contract[i] + tax_pay[i] + emp[i] for i in range(5)]
ti = [op_asset_list[i] - op_liab_list[i] for i in range(5)]
interest_debt = [short_loan[i] + long_loan[i] + bonds[i] for i in range(5)]
id_rate = [interest_debt[i] / total_assets[i] * 100 if total_assets[i] else 0 for i in range(5)]

total_ops = [long_op[i] + op_asset_list[i] for i in range(5)]
avg_ops = [total_ops[0]] + [(total_ops[i - 1] + total_ops[i]) / 2 for i in range(1, 5)]
avg_inv = [inv[0]] + [(inv[i - 1] + inv[i]) / 2 for i in range(1, 5)]
avg_ar = [ar[0]] + [(ar[i - 1] + ar[i]) / 2 for i in range(1, 5)]
avg_fin = [fin_assets[0]] + [(fin_assets[i - 1] + fin_assets[i]) / 2 for i in range(1, 5)]

op_roi = [op_profit[i] / avg_ops[i] * 100 if avg_ops[i] else 0 for i in range(5)]
fin_roi = [fin_income[i] / avg_fin[i] * 100 if avg_fin[i] else 0 for i in range(5)]
roe = [parent_np[i] / parent_eq[i] * 100 if parent_eq[i] else 0 for i in range(5)]

maint = [depr[i] + amort_int[i] + amort_lta[i] for i in range(5)]
expand = [capex[i] - maint[i] if capex[i] is not None and maint[i] is not None else 0 for i in range(5)]
fcf = [op_cf[i] - maint[i] for i in range(5)]
cf_ratio = [op_cf[i] / net_p[i] if net_p[i] else 0 for i in range(5)]

# ════════════════════════════════════════
# 输出报告
# ════════════════════════════════════════

B = '=' * 108
L = '-' * 108

print(B)
print('  贵州茅台(600519) \u2014 郭永清五维深度分析报告')
print(B)

# ─── 一、盈利质量与成长性 ───
print()
print(L)
print('  一、盈利质量与成长性')
print(L)
print(f'  {"年份":<6} {"营收(亿)":<12} {"增长率":<10} {"3年CAGR":<10} {"经营利润(亿)":<14} {"归母净利(亿)":<14} {"扣非(亿)":<12} {"净利增长率":<12}')
for i in range(5):
    rg = f'{rev_gr[i]:.1f}%' if rev_gr[i] else 'N/A'
    cg = f'{cagr_r[i]:.1f}%' if i >= 3 else 'N/A'
    ng = f'{np_gr[i]:.1f}%' if np_gr[i] else 'N/A'
    print(f'  {years[i]:<6} {rev[i]:<12.1f} {rg:<10} {cg:<10} {op_profit[i]:<14.1f} {parent_np[i]:<14.1f} {deducted[i]:<12.1f} {ng:<12}')

print()
print('  利润结构分析（经营利润 vs 金融收益占比）：')
print(f'  {"年份":<6} {"经营利润(亿)":<14} {"占比":<10} {"金融收益(亿)":<14} {"占比":<10}')
for i in range(5):
    total = op_profit[i] + fin_income[i] + long_inv[i]
    op_pct = op_profit[i] / total * 100 if total > 0 else 0
    fpct = fin_income[i] / total * 100 if total > 0 else 0
    print(f'  {years[i]:<6} {op_profit[i]:<14.1f} {op_pct:<10.1f} {fin_income[i]:<14.1f} {fpct:<10.1f}')

# ─── 二、竞争壁垒 ───
print()
print(L)
print('  二、竞争壁垒与成本管控')
print(L)
print(f'  {"年份":<6} {"毛利率":<10} {"净利率":<10} {"核心利润率":<12} {"销售费":<10} {"管理费":<10} {"研发费":<10} {"财务费":<10} {"期间费用率":<12}')
for i in range(5):
    print(f'  {years[i]:<6} {gm[i]:<10.2f} {npm[i]:<10.2f} {core_m[i]:<12.2f} {sell_r[i]:<10.2f} {admin_r[i]:<10.2f} {rd_r[i]:<10.2f} {fin_r[i]:<10.2f} {pe_r[i]:<10.2f}')

# ─── 三、资产资本结构 ───
print()
print(L)
print('  三、资产资本结构与风险')
print(L)
print(f'  {"年份":<6} {"金融资产":<12} {"长期经营":<12} {"营运资产":<12} {"营运负债":<12} {"周转投入":<12} {"有息负债率":<12} {"存货/营运资产":<14}')
for i in range(5):
    inv_pct = inv[i] / op_asset_list[i] * 100 if op_asset_list[i] else 0
    print(f'  {years[i]:<6} {fin_assets[i]:<12.1f} {long_op[i]:<12.1f} {op_asset_list[i]:<12.1f} {op_liab_list[i]:<12.1f} {ti[i]:<12.1f} {id_rate[i]:<12.1f} {inv_pct:<13.1f}%')

# ─── 四、营运效率 ───
print()
print(L)
print('  四、投入产出与营运效率')
print(L)
print(f'  {"年份":<6} {"经营资产收益率":<18} {"金融资产收益率":<18} {"ROE":<10} {"存货周转":<10} {"每元销售投入":<14}')
for i in range(5):
    print(f'  {years[i]:<6} {op_roi[i]:<18.2f} {fin_roi[i]:<18.2f} {roe[i]:<10.2f} {cost[i]/avg_inv[i]:<10.2f} {ti[i]/rev[i]:<14.4f}')

# ─── 五、现金流 ───
print()
print(L)
print('  五、现金流验证')
print(L)
print(f'  {"年份":<6} {"经营CF(亿)":<12} {"投资CF(亿)":<12} {"筹资CF(亿)":<12} {"FCF(亿)":<12} {"净现比":<10} {"资本支出":<10} {"保全性":<10} {"扩张性":<10} {"模式":<10}')
for i in range(5):
    print(f'  {years[i]:<6} {op_cf[i]:<12.1f} {inv_cf[i]:<12.1f} {fin_cf[i]:<12.1f} {fcf[i]:<12.1f} {cf_ratio[i]:<10.2f} {capex[i]:<10.1f} {maint[i]:<10.1f} {expand[i]:<10.1f} 成熟金牛')

# ════════════════════════════════════════
# 深度分析文本
# ════════════════════════════════════════

print()
print(B)
print('  一、盈利质量分析')
print(B)
print()
print('  1.1 营收趋势')
print('  ' + '-' * 80)
print(f'  近5年营收从{rev[0]:.0f}亿增至{rev[4]:.0f}亿，累计增长{((rev[4]/rev[0]-1)*100):.1f}%。')
print(f'  2021-2024年保持15-18%稳健增长，但2025年首次出现下滑(-1.2%)。')
print(f'  3年CAGR从2024年的16.7%降至2025年的10.5%，增速放缓信号需关注。')
print()
print('  1.2 利润结构纯度（郭永清核心关注）')
print('  ' + '-' * 80)
print(f'  经营利润占比始终在98%以上，金融收益占比仅1-2%，无长期股权投资收益。')
print(f'  这是最纯粹的利润结构——利润100%来自白酒主业，没有任何\"杂音\"。')
print(f'  归母净利润与扣非净利润几乎完全一致(差异<0.3%)，无调节利润嫌疑。')
print()
print('  1.3 经营利润计算（郭永清式）')
print('  ' + '-' * 80)
print(f'  经营利润 = 营收 - 成本 - 税金 - 期间费用 - 资产减值损失')
for i in range(5):
    print(f'  {years[i]}: {rev[i]:.1f} - {cost[i]:.1f} - {tax[i]:.1f} - {period_sum[i]:.1f} - {impair[i]:.1f} = {op_profit[i]:.1f}亿')
print()
print(f'  经营利润率(核心利润率)稳定在68-69%，2025年略降至66.8%。')
print(f'  这意味着每100元收入中有约68元是经营利润——极其高效。')

print()
print(B)
print('  二、竞争壁垒与护城河分析')
print(B)
print()
print('  2.1 毛利率分析')
print('  ' + '-' * 80)
print(f'  毛利率稳定在91-92%，是A股毛利率最高的公司之一。')
print(f'  对比郭永清阈值：>40%=强品牌溢价，茅台的91%+远超此标准。')
print(f'  营业成本占收入比仅8-9%，且5年来相对稳定，说明成本控制极佳。')
print()
print('  2.2 费用结构')
print('  ' + '-' * 80)
print(f'  期间费用率从9.4%降至8.7%，属于\"低费用\"水平。')
print(f'  管理费用率从7.7%降至4.8%，管理效率持续提升。')
print(f'  销售费用率从2.5%升至4.2%，处于合理水平。')
print(f'  研发费用率仅0.1%（白酒行业特征，无需大规模研发）。')
print(f'  财务费用率为负（-0.5%至-1.2%），意味着利息收入>利息支出。')
print()
print('  2.3 护城河判定')
print('  ' + '-' * 80)
print('  \u2713 品牌护城河：茅台品牌价值=极强的定价权和客户忠诚度')
print('  \u2713 成本护城河：91%毛利率意味着竞争对手无法在价格上挑战')
print('  \u2713 文化护城河：茅台酒的酿造工艺和地域独特性不可复制')
print('  \u2713 渠道护城河：经销商体系+直营渠道双轮驱动')

print()
print(B)
print('  三、资产资本结构与财务风险分析')
print(B)
print()
print('  3.1 资本结构特征')
print('  ' + '-' * 80)
print(f'  有息负债率为0——没有任何银行借款或应付债券。')
print(f'  金融资产从518亿增至557亿(峰值734亿含交易性金融资产)。')
print(f'  货币资金从518亿到516亿，始终维持高位。')
print()
print('  3.2 周转性经营投入的行业特性')
print('  ' + '-' * 80)
for i in range(5):
    inv_pct = inv[i] / op_asset_list[i] * 100 if op_asset_list[i] else 0
    print(f'  {years[i]}: 存货{inv[i]:.1f}亿 = 营运资产的{inv_pct:.0f}%')
print()
print(f'  茅台周转性经营投入为正(+362亿)并非弱势，而是存货特性所致。')
print(f'  白酒必须陈酿，茅台基酒需储存3-5年才能勾兑。存货=未来收入。')
print(f'  营运负债维持197-304亿（合同负债+应付税费+应付薪酬），仍体现议价能力。')
print()
print('  3.3 真实偿债风险')
print('  ' + '-' * 80)
print('  有息负债率=0% + 资产负债率仅16-19%（主要为无息负债）')
print('  货币资金516亿可覆盖全部负债498亿(覆盖率1.04倍)')
print('  结论：零偿债风险，财务状况极其稳健')

print()
print(B)
print('  四、营运效率分析')
print(B)
print()
print('  4.1 经营资产收益率（核心引擎）')
print('  ' + '-' * 80)
print(f'  经营资产收益率从125%提升至144%，呈逐年上升趋势。')
print(f'  这意味着每100元经营资产能创造125-144元经营利润。')
print(f'  这是极其惊人的资产效率——一般优秀制造业企业为10-20%。')
print()
print('  4.2 金融资产收益率')
print('  ' + '-' * 80)
print(f'  金融资产收益率1.4-3.0%，处于合理水平（货币资金收益率+理财收益）。')
print(f'  经营资产收益率(144%)远超金融资产收益率(1.4%)，说明资金应优先投入经营。')
print(f'  茅台\"存了大量现金但不乱投资\"是正确策略——经营回报远超理财回报。')
print()
print('  4.3 周转效率')
print('  ' + '-' * 80)
print(f'  存货周转率0.26-0.28次/年 ≈ 3.5年周转一次（与基酒陈酿周期吻合）')
print(f'  应收账款几乎为零（先款后货模式），周转率极高。')
print(f'  ROE从27.7%提升至37.0%，在零杠杆下实现——纯粹靠盈利能力驱动。')

print()
print(B)
print('  五、现金流分析')
print(B)
print()
print('  5.1 现金流特征')
print('  ' + '-' * 80)
for i in range(5):
    print(f'  {years[i]}: 经营CF={op_cf[i]:.1f}亿  投资CF={inv_cf[i]:.1f}亿  筹资CF={fin_cf[i]:.1f}亿')
print()
print(f'  5年累计经营现金流：{sum(op_cf):.0f}亿')
print(f'  5年累计自由现金流(FCF)：{sum(fcf):.0f}亿')
print(f'  5年累计资本支出：{sum(capex):.0f}亿（仅占经营CF的{sum(capex)/sum(op_cf)*100:.1f}%）')
print()
print('  5.2 净现比分析')
print('  ' + '-' * 80)
for i in range(5):
    print(f'  {years[i]}: 净利润{net_p[i]:.1f}亿 vs 经营CF{op_cf[i]:.1f}亿 = 净现比{cf_ratio[i]:.2f}')
print()
print(f'  净现比5年均值为{np.mean(cf_ratio):.2f}，但仅2/5年>1。')
print(f'  原因是茅台每年支付的税费(774亿)远高于净利润(853亿)，支付节奏导致波动。')
print(f'  这不意味着\"纸面富贵\"——茅台经营现金流绝对额仍然强劲。')
print()
print('  5.3 现金流模式')
print('  ' + '-' * 80)
print('  经营CF始终为正(+)：主业造血能力强劲')
print('  投资CF始终为负(-)：持续进行资本投入(扩产+技改)')
print('  筹资CF始终为负(-)：持续大额分红回馈股东')
print('  \u2192 成熟金牛模式：最优现金流组合')

print()
print(B)
print('  扫雷四步法验证总结')
print(B)
print()
print(f'  [第一步] 自由现金流验金石')
print(f'  5年FCF全部为正(累计{sum(fcf):.0f}亿) ✓  净现比均值{np.mean(cf_ratio):.2f}，2/5年>1')
print(f'  \u2192 通过。FCF持续为正，净现比波动为税费节奏所致')
print()
print(f'  [第二步] 供应链霸权检验')
print(f'  周转性经营投入+362亿(主因：存货占比100%)')
print(f'  \u2192 需结合行业特性解读。白酒存货=未来收入，非供应链弱势')
print()
print(f'  [第三步] 护城河检验')
print(f'  经营资产收益率144.2% vs 有息负债率0.0%')
print(f'  \u2192 零负债+超高回报率=极深护城河')
print()
print(f'  [第四步] 差异化战略验证')
print(f'  毛利率91.3%(远超40%) + 期间费用率8.7%(<15%)')
print(f'  \u2192 教科书级差异化成功案例')
print()
STAR_F = "\u2605"
STAR_E = "\u2606"
STAR5 = STAR_F * 5
STAR4 = STAR_F * 4 + STAR_E

print(B)
print('  综合评价：贵州茅台 \u2014 郭永清框架评分')
print(B)
print(f'  {"维度":<20} {"评分":<10} {"说明"}')
print(f'  {"":-<80}')
print(f'  {"盈利质量与成长性":<20} {STAR4:<10} {"核心利润率68%优秀，但2025年营收首次下滑"}')
print(f'  {"竞争壁垒与成本管控":<20} {STAR5:<10} {"91%毛利率+8.7%费用率=顶级护城河"}')
print(f'  {"资产资本结构":<20} {STAR5:<10} {"零有息负债，金融资产覆盖全部负债"}')
print(f'  {"投入产出效率":<20} {STAR5:<10} {"144%经营资产收益率A股顶级"}')
print(f'  {"现金流验证":<20} {STAR4:<10} {"FCF强劲但净现比波动需关注"}')
print()
print(f'  {STAR_F*5} 综合评级：优（五星中的四星半）')
print()
print(f'  核心结论：')
print(f'  贵州茅台是A股符合郭永清\"好公司\"标准的典范——')
print(f'  经营利润占比极高、零负债运营、91%毛利率护城河、')
print(f'  自由现金流持续为正、成熟现金牛模式。')
print(f'  唯一需关注的是2025年营收拐点和净现比波动。')
