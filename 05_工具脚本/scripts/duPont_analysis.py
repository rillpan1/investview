"""
杜邦分析工具
用途：自动计算ROE杜邦分解
"""


def dupont_decomposition(
    net_profit: float,
    revenue: float,
    total_assets: float,
    equity: float,
) -> dict:
    """
    杜邦分析三因素分解
    ROE = 净利率 × 资产周转率 × 权益乘数
    """
    net_margin = net_profit / revenue
    asset_turnover = revenue / total_assets
    leverage = total_assets / equity
    roe = net_margin * asset_turnover * leverage

    return {
        "net_margin": net_margin,
        "asset_turnover": asset_turnover,
        "leverage": leverage,
        "roe": roe,
    }


def dupont_five_factor(
    net_profit: float,
    pretax_profit: float,
    ebit: float,
    revenue: float,
    total_assets: float,
    equity: float,
) -> dict:
    """
    杜邦分析五因素分解（进阶）
    ROE = 净利率 × 资产周转率 × 权益乘数 × 税收负担率 × 利息负担率
    """
    tax_burden = net_profit / pretax_profit
    interest_burden = pretax_profit / ebit
    net_margin = ebit / revenue
    asset_turnover = revenue / total_assets
    leverage = total_assets / equity
    roe = tax_burden * interest_burden * net_margin * asset_turnover * leverage

    return {
        "tax_burden": tax_burden,
        "interest_burden": interest_burden,
        "ebit_margin": net_margin,
        "asset_turnover": asset_turnover,
        "leverage": leverage,
        "roe": roe,
    }
