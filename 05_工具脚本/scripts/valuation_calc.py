"""
估值计算工具
用途：DCF估值、相对估值计算
"""


def dcf_valuation(
    free_cashflows: list[float],
    terminal_growth_rate: float = 0.03,
    wacc: float = 0.10,
    shares_outstanding: int = 1,
):
    """
    DCF估值计算
    Args:
        free_cashflows: 预测期自由现金流列表
        terminal_growth_rate: 终端增长率
        wacc: 加权平均资本成本
        shares_outstanding: 总股本
    Returns:
        每股价值
    """
    # TODO: implement DCF
    pass


def relative_valuation(
    metric: float, peer_pe: float, premium: float = 0.0
):
    """
    相对估值法
    """
    # TODO: implement relative valuation
    pass
