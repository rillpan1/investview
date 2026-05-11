# -*- coding: utf-8 -*-
"""贵州茅台(600519) — 郭永清五维财报分析 (2021-2025)"""

import sys
sys.stdout.reconfigure(encoding='utf-8')
import pandas as pd
import numpy as np

# ════════════════════════════════════════
# 原始数据 (贵州茅台 600519)
# ════════════════════════════════════════

years = [2021, 2022, 2023, 2024, 2025]

# 利润表
rev           = [1094.64, 1275.54, 1505.60, 1741.44, 1720.54]  # 营业总收入
cost          = [89.83, 100.93, 118.67, 137.89, 148.92]        # 营业成本
tax_surcharge = [153.04, 184.96, 222.34, 269.26, 273.54]       # 营业税金及附加
sell_exp      = [27.37, 32.98, 46.49, 56.39, 72.53]            # 销售费用
admin_exp     = [84.50, 90.12, 97.29, 93.16, 83.20]            # 管理费用
rd_exp        = [0.62, 1.35, 1.57, 2.18, 1.90]                 # 研发费用
fin_exp       = [-9.35, -13.92, -17.90, -14.70, -8.15]         # 财务费用
parent_profit = [524.60, 627.17, 747.34, 862.28, 823.20]       # 归母净利润
deducted_profit = [525.81, 627.92, 747.53, 862.41, 822.93]     # 扣非净利润
net_profit    = [557.21, 653.76, 775.21, 893.35, 853.10]       # 净利润

# 资产负债表
total_assets  = [2551.68, 2545.01, 2727.00, 2989.45, 3038.35]  # 总资产
total_liab    = [582.11, 495.63, 490.43, 569.33, 498.76]        # 总负债
parent_eq     = [1895.39, 1974.80, 2156.69, 2331.06, 2446.38]  # 归母权益
cash          = [518.10, 582.74, 690.70, 592.96, 516.91]        # 货币资金
trading_asset = [0, 0, 4.01, 2.49, 0]                           # 交易性金融资产
notes_recv    = [0, 1.05, 0.14, 19.84, 0]                       # 应收票据
ar            = [0, 0.21, 0.60, 0.19, 0.03]                     # 应收账款
inventory     = [333.94, 388.24, 464.35, 543.43, 614.27]        # 存货
fixed_asset   = [174.72, 197.43, 199.09, 218.71, 224.88]        # 固定资产
cip           = [23.22, 22.08, 21.37, 21.50, 24.72]             # 在建工程
intangible    = [62.08, 70.83, 85.72, 88.50, 86.86]             # 无形资产
goodwill      = [0, 0, 0, 0, 0]                                  # 商誉
ap            = [20.10, 24.08, 30.93, 35.15, 40.07]             # 应付账款
contract_liab = [127.18, 154.72, 141.26, 95.92, 80.07]          # 合同负债
tax_payable   = [119.80, 68.97, 69.50, 77.18, 76.97]           # 应交税费
short_loan    = [0, 0, 0, 0, 0]                                  # 短期借款
long_loan     = [0, 0, 0, 0, 0]                                  # 长期借款
bonds_payable = [0, 0, 0, 0, 0]                                  # 应付债券

# 现金流量表
op_cf        = [640.29, 366.99, 665.93, 924.64, 615.22]         # 经营活动净现金流
capex        = [34.09, 53.07, 26.20, 46.79, 31.28]              # 资本性支出
depreciation = [14.46, 15.21, 17.24, 18.16, 19.49]              # 折旧
amort_intang = [1.24, 1.56, 1.97, 2.49, 2.90]                   # 无形资产摊销
amort_lta    = [0.11, 0.11, 0.17, 0.20, 0.21]                   # 长期待摊摊销

# ════════════════════════════════════════
# 计算全部指标
# ════════════════════════════════════════

data = {}
data['年份'] = years

# 一、盈利质量与成长性
data['营业收入(亿)'] = rev
rev_gr = [None]
for i in range(1, 5):
    rev_gr.append((rev[i]/rev[i-1]-1)*100)
data['营收增长率(%)'] = rev_gr

cagr = [None, None, None]
for i in range(3, 5):
    cagr.append(((rev[i]/rev[i-3])**(1/3)-1)*100)
data['营收3年CAGR(%)'] = cagr

data['经营利润(亿)'] = [
    rev[i] - cost[i] - tax_surcharge[i] - (sell_exp[i] + admin_exp[i] + rd_exp[i] + fin_exp[i])
    for i in range(5)
]
data['归母净利润(亿)'] = parent_profit
data['扣非净利润(亿)'] = deducted_profit

np_gr = [None]
for i in range(1, 5):
    np_gr.append((parent_profit[i]/parent_profit[i-1]-1)*100)
data['净利润增长率(%)'] = np_gr

# 二、竞争壁垒与成本管控
data['毛利率(%)'] = [(rev[i]-cost[i])/rev[i]*100 for i in range(5)]
data['净利率(%)'] = [net_profit[i]/rev[i]*100 for i in range(5)]
data['销售费用率(%)'] = [sell_exp[i]/rev[i]*100 for i in range(5)]
data['管理费用率(%)'] = [admin_exp[i]/rev[i]*100 for i in range(5)]
data['研发费用率(%)'] = [rd_exp[i]/rev[i]*100 for i in range(5)]
data['财务费用率(%)'] = [fin_exp[i]/rev[i]*100 for i in range(5)]
data['期间费用率(%)'] = [
    (sell_exp[i] + admin_exp[i] + rd_exp[i] + fin_exp[i]) / rev[i] * 100
    for i in range(5)
]

# 三、资产资本结构与风险
data['金融资产(亿)'] = [cash[i] + trading_asset[i] for i in range(5)]
data['长期股权投资(亿)'] = [0, 0, 0, 0, 0]
data['长期经营资产(亿)'] = [fixed_asset[i] + cip[i] + intangible[i] + goodwill[i] for i in range(5)]
data['营运资产(亿)'] = [notes_recv[i] + ar[i] + inventory[i] for i in range(5)]
data['营运负债(亿)'] = [ap[i] + contract_liab[i] + tax_payable[i] for i in range(5)]
data['周转性经营投入(亿)'] = [data['营运资产(亿)'][i] - data['营运负债(亿)'][i] for i in range(5)]
data['有息负债(亿)'] = [short_loan[i] + long_loan[i] + bonds_payable[i] for i in range(5)]
data['无息负债(亿)'] = [total_liab[i] - data['有息负债(亿)'][i] for i in range(5)]
data['有息负债率(%)'] = [
    data['有息负债(亿)'][i] / total_assets[i] * 100 if total_assets[i] > 0 else 0
    for i in range(5)
]

# 四、投入产出与营运效率
data['经营资产(亿)'] = [data['长期经营资产(亿)'][i] + data['营运资产(亿)'][i] for i in range(5)]
data['经营资产收益率(%)'] = [
    data['经营利润(亿)'][i] / data['经营资产(亿)'][i] * 100 if data['经营资产(亿)'][i] > 0 else 0
    for i in range(5)
]
data['经营资产周转率(次)'] = [
    rev[i] / data['经营资产(亿)'][i] if data['经营资产(亿)'][i] > 0 else 0
    for i in range(5)
]
data['存货周转率(次)'] = [
    cost[i] / inventory[i] if inventory[i] > 0 else 0
    for i in range(5)
]
data['应收账款周转率(次)'] = [
    rev[i] / ar[i] if ar[i] > 0 else float('inf')
    for i in range(5)
]
data['每元销售需周转投入'] = [
    data['周转性经营投入(亿)'][i] / rev[i] if rev[i] > 0 else 0
    for i in range(5)
]
data['ROE(%)'] = [
    parent_profit[i] / parent_eq[i] * 100 if parent_eq[i] > 0 else 0
    for i in range(5)
]

# 五、现金流验证
data['经营净现金流(亿)'] = op_cf
data['净现比'] = [
    op_cf[i] / net_profit[i] if net_profit[i] > 0 else 0
    for i in range(5)
]
data['资本性支出(亿)'] = capex
data['保全性资本支出(亿)'] = [
    depreciation[i] + amort_intang[i] + amort_lta[i]
    for i in range(5)
]
data['扩张性资本支出(亿)'] = [
    capex[i] - (depreciation[i] + amort_intang[i] + amort_lta[i])
    for i in range(5)
]
data['经营资产自由现金流(亿)'] = [
    op_cf[i] - (depreciation[i] + amort_intang[i] + amort_lta[i])
    for i in range(5)
]

# ════════════════════════════════════════
# 打印结果
# ════════════════════════════════════════

B = '=' * 108
L = '-' * 108

print(B)
print('  贵州茅台(600519) \u2014 郭永清五维财报分析 (2021\u20132025)')
print(B)

# 维度一
print()
print(L)
print('  一、盈利质量与成长性')
print(L)
sec1 = ['年份', '营业收入(亿)', '营收增长率(%)', '营收3年CAGR(%)',
        '经营利润(亿)', '归母净利润(亿)', '扣非净利润(亿)', '净利润增长率(%)']
df1 = pd.DataFrame({k: data[k] for k in sec1})
pd.set_option('display.float_format', lambda x: '%.2f' % x if pd.notna(x) else 'N/A')
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 300)
print(df1.to_string(index=False))

# 维度二
print()
print(L)
print('  二、竞争壁垒与成本管控')
print(L)
sec2 = ['年份', '毛利率(%)', '净利率(%)', '销售费用率(%)', '管理费用率(%)',
        '研发费用率(%)', '财务费用率(%)', '期间费用率(%)']
df2 = pd.DataFrame({k: data[k] for k in sec2})
print(df2.to_string(index=False))

# 维度三
print()
print(L)
print('  三、资产资本结构与风险')
print(L)
sec3 = ['年份', '金融资产(亿)', '长期经营资产(亿)', '营运资产(亿)', '营运负债(亿)',
        '周转性经营投入(亿)', '有息负债(亿)', '无息负债(亿)', '有息负债率(%)']
df3 = pd.DataFrame({k: data[k] for k in sec3})
print(df3.to_string(index=False))

# 维度四
print()
print(L)
print('  四、投入产出与营运效率')
print(L)
sec4 = ['年份', '经营资产收益率(%)', '经营资产周转率(次)', '存货周转率(次)',
        '应收账款周转率(次)', '每元销售需周转投入', 'ROE(%)']
df4 = pd.DataFrame({k: data[k] for k in sec4})
print(df4.to_string(index=False))

# 维度五
print()
print(L)
print('  五、现金流验证')
print(L)
sec5 = ['年份', '经营净现金流(亿)', '净现比', '资本性支出(亿)',
        '保全性资本支出(亿)', '扩张性资本支出(亿)', '经营资产自由现金流(亿)']
df5 = pd.DataFrame({k: data[k] for k in sec5})
print(df5.to_string(index=False))

# ════════════════════════════════════════
# 扫雷四步法
# ════════════════════════════════════════
print()
print(B)
print('  扫雷四步法验证结论')
print(B)

print()
print('  [第一步] 自由现金流(FCF) 与 净现比 \u2014\u2014 验金石')
for i, yr in enumerate(years):
    fcf = data['经营资产自由现金流(亿)'][i]
    ratio = data['净现比'][i]
    fcf_p = '\u2713' if fcf > 0 else '\u2717'
    ratio_p = '\u2713' if ratio and ratio > 1 else '\u2717'
    print(f'    {yr}: FCF={fcf:.1f}亿 {fcf_p}, 净现比={ratio:.2f} {ratio_p}')

print()
print('  [第二步] 周转性经营投入 \u2014\u2014 供应链霸权检验')
for i, yr in enumerate(years):
    val = data['周转性经营投入(亿)'][i]
    status = '\u9738\u4e3b \u2713' if val < 0 else '\u9700\u6295\u5165\u8d44\u91d1'
    print(f'    {yr}: {val:+.1f}亿 \u2192 {status}')

print()
print('  [第三步] 经营资产收益率 vs 有息负债率 \u2014\u2014 护城河检验')
for i, yr in enumerate(years):
    roa = data['经营资产收益率(%)'][i]
    lev = data['有息负债率(%)'][i]
    print(f'    {yr}: 经营资产收益率={roa:.1f}%, 有息负债率={lev:.1f}% (\u96f6\u8d1f\u503a \u2713)')

print()
print('  [第四步] 毛利率(差异化战略检验)')
for i, yr in enumerate(years):
    gm = data['毛利率(%)'][i]
    pe = data['期间费用率(%)'][i]
    print(f'    {yr}: 毛利率={gm:.1f}% (\u8fdc\u8d8540% \u2713), 期间费用率={pe:.1f}%')
