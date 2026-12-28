"""rnn_synthetic_stock.csv 생성 스크립트 (시드 고정 합성 주가 데이터).

실행: python datasets/rnn_make_stock.py
교재의 삼성전자 일봉(FinanceDataReader) 대신 사용한다. 컬럼 구성은 교재와 동일(Open/High/Low/Close/Volume/Change).
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
dates = pd.bdate_range("2012-01-02", periods=2500, name="Date")
n = len(dates)

# 변동성 국면(regime)이 바뀌는 기하 브라운 운동
vol = np.where((np.arange(n) // 250) % 2 == 0, 0.012, 0.020)
ret = rng.normal(0.0004, vol)
close = np.round(30000 * np.exp(np.cumsum(ret)), -1)

open_ = np.round(np.r_[close[0], close[:-1]] * (1 + rng.normal(0, 0.004, n)), -1)
high = np.round(np.maximum(open_, close) * (1 + np.abs(rng.normal(0, 0.006, n))), -1)
low = np.round(np.minimum(open_, close) * (1 - np.abs(rng.normal(0, 0.006, n))), -1)
volume = (rng.lognormal(13.0, 0.35, n) * (1 + 25 * np.abs(ret))).astype(int)
volume[rng.choice(np.arange(5, n), 4, replace=False)] = 0  # 교재처럼 거래량 0 인 이상치 행

df = pd.DataFrame({"Open": open_, "High": high, "Low": low, "Close": close,
                   "Volume": volume}, index=dates)
df["Change"] = df["Close"].pct_change().round(4)
out = Path(__file__).with_name("rnn_synthetic_stock.csv")
df.to_csv(out)
print(out, df.shape)
