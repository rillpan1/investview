"""
财报数据下载工具
用途：自动下载上市公司财报数据
目标数据源：Tushare / AKShare /东方财富

用法：
    python fetch_financials.py --code 600519 --start 2020 --end 2025
"""

import argparse
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def fetch_income_statement(code: str, start_year: int, end_year: int):
    """下载利润表数据"""
    # TODO: 接入数据源 API
    pass


def fetch_balance_sheet(code: str, start_year: int, end_year: int):
    """下载资产负债表数据"""
    # TODO: 接入数据源 API
    pass


def fetch_cashflow(code: str, start_year: int, end_year: int):
    """下载现金流量表数据"""
    # TODO: 接入数据源 API
    pass


def main():
    parser = argparse.ArgumentParser(description="下载上市公司财报数据")
    parser.add_argument("--code", required=True, help="股票代码，如 600519")
    parser.add_argument("--start", type=int, default=2020, help="起始年份")
    parser.add_argument("--end", type=int, default=2025, help="结束年份")
    parser.add_argument("--output", help="输出目录")

    args = parser.parse_args()
    logging.info(f"开始下载 {args.code} 财报数据 ({args.start}-{args.end})")

    # TODO: implement download logic


if __name__ == "__main__":
    main()
