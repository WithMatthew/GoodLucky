import pandas as pd
import numpy as np

prices = pd.Series(
    [200, 210, 189, 198.45, 218.295],
    index=["D1", "D2", "D3", "D4", "D5"],
    name="prices",
)

r = prices.pct_change().rename("r")
log_r = np.log(prices / prices.shift(1)).rename("log_r")

print(r.sum())

real_interest = prices.loc["D5"] / prices.loc["D1"] - 1
print(real_interest)
print(np.exp(log_r.sum()) - 1)

print(r - log_r)


def annualize(r, periods_per_year=252):
    daily_mean = r.mean()
    ann_mean = daily_mean * periods_per_year
    ann_vol = r.std() * np.sqrt(periods_per_year)
    return ann_mean, ann_vol


five_day_return = pd.Series(
    [0.010, -0.005, 0.002, -0.008, 0.006],
    index=["D1", "D2", "D3", "D4", "D5"],
    name="five_day_return",
)

m, v = annualize(five_day_return)
print(m)
print(v)

week_return = pd.Series(
    [0.02, -0.01, 0.015, -0.025, 0.01],
    index=["W1", "W2", "W3", "W4", "W5"],
    name="week_return",
)

wm, wv = annualize(week_return, 52)
print(wm)
print(wv)

err_wm, err_wv = annualize(week_return)
print(err_wm)
print(err_wv)

print(err_wm / wm)
print(err_wv / wv)


def my_std(r, ddof=1):
    r_mean = r.mean()
    r_mad = r - r_mean
    r_mad_square = r_mad**2
    r_v = r_mad_square.sum()
    n = r.count()
    r_v = r_v / (n - ddof)
    r_std = np.sqrt(r_v)
    return r_std


w08_test_data = pd.Series([-0.01, 0.03, -0.01, 0.03], index=["D1", "D2", "D3", "D4"])

w08_std_1 = my_std(w08_test_data, 1)
print(w08_std_1)
print(w08_test_data.std(ddof=1))

w08_std_2 = my_std(w08_test_data, 0)
print(w08_std_2)
print(w08_test_data.std(ddof=0))

print(my_std(r))
print(r.std())
