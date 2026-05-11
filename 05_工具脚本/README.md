# 05 — 工具脚本

研究辅助工具集合。

## 使用方式

```bash
pip install -r requirements.txt
python scripts/fetch_financials.py --code 600519
```

## 脚本索引

| 脚本 | 功能 | 状态 |
|------|------|------|
| `fetch_financials.py` | 下载上市公司财报数据 | 待开发 |
| `duPont_analysis.py` | 杜邦分析自动计算 | 待开发 |
| `valuation_calc.py` | DCF/相对估值计算器 | 待开发 |
| `industry_data.py` | 行业数据采集 | 待开发 |

## 配置

API Key 等敏感信息存放在 `config/config.yaml`（不纳入版本控制），参考 `config/config.example.yaml`。
