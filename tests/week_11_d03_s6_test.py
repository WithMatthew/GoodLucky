r"""W11D03-S6 编码关卡 1：真实 7 只 ETF 的收益率矩阵、累计净值与按自身波动定阈值。

数据骨架由 AI 提供；核心计算由学习者编写。
在仓库根目录运行：
    .venv\Scripts\python.exe -X utf8 -B -m tests.week_11_d03_s6_test
"""

import numpy as np
import pandas as pd

from src.cross_asset_data import load_prices

SNAPSHOT_ID = "20261127T133633064816Z"

# {代码: DataFrame}，键为 SPY QQQ EFA TLT IEF GLD BIL，
# 每张表的索引是日期，列为 open/high/low/close/adj_close/volume
raw = load_prices(SNAPSHOT_ID)
print(list(raw.keys()))

# ---- 学习者从这里开始写 ----

adj_cols = {}
for sym, frame in raw.items():
    adj_cols[sym] = frame["adj_close"]
adj = pd.DataFrame(adj_cols)  # shape = (4427, 7)
print(adj.shape)

rets = adj.pct_change()  # rets.isna().sum() ,each colume has 1 NaN
print(rets.isna().sum())

print(rets.loc["2008-10-13"])

# 首行需要为NaN,这pct_change表示的是当日与前一日相比的收益率，首行之前没有前一天的数据，那么如果写0的话，
# 就表示首行代表的当日价值和前一日价值（adj_close)相同，意义完全就不一样了
