import pandas as pd
import numpy as np
from pandas._libs.tslibs import periods_per_day
from pandas.core.arrays import period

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


print("======================================")


def t_stat(r):
    ret = r.mean() / (r.std() / np.sqrt(r.count()))
    return ret


print(t_stat(five_day_return))
print(t_stat(r))


def sharpe_ann(r, periods_per_year=252):
    sr_ann = (r.mean() / r.std()) * np.sqrt(periods_per_year)
    return sr_ann


print(sharpe_ann(five_day_return))

years = five_day_return.count() / 252
print(sharpe_ann(five_day_return) * np.sqrt(years))


def my_corr(x, y):
    dev_x = x - x.mean()
    dev_y = y - y.mean()
    sum_xy = (dev_x * dev_y).sum()
    ss_x = (np.square(dev_x)).sum()
    ss_y = (np.square(dev_y)).sum()
    corr = sum_xy / np.sqrt(ss_x * ss_y)
    return corr


x = pd.Series([0.02, 0.00, 0.02, 0.00])
y = pd.Series([0.02, 0.01, 0.01, 0.00])

corr_ret0 = my_corr(x, y)
corr_ret1 = x.corr(y)
print(corr_ret0, corr_ret1)

a = pd.Series([0.03, 0.01, 0.03, 0.01])
b = pd.Series([0.00, 0.02, 0.01, 0.01])

corr_ret2 = my_corr(a, b)
corr_ret3 = a.corr(b)

print(corr_ret2, corr_ret3)

print(my_corr(a, b + 0.01))  # 因为dev_x和dev_y没有变
print(
    my_corr(a, b * 2)
)  # 因为乘积分子多出来的倍数，分母也多出了同样的倍数（平方再开方）


def port_vol(w1, s1, s2, rho):
    w2 = 1 - w1
    ss = w1 * w1 * s1 * s1 + w2 * w2 * s2 * s2 + 2 * w1 * w2 * rho * s1 * s2
    s_std = np.sqrt(ss)
    return s_std


print(port_vol(0.6, 0.15, 0.05, 1))  # 0.11
print(port_vol(0.6, 0.15, 0.05, 0))  # 0.0922
print(port_vol(0.6, 0.15, 0.05, -0.3))  # 0.0861


def port_vol_org(w1, x, y):
    w2 = 1 - w1
    dev_x = x - x.mean()
    dev_y = y - y.mean()
    dev_x *= w1
    dev_y *= w2
    rp = dev_x + dev_y
    return rp.std()


print("port_vol xy ", port_vol(0.7, x.std(), y.std(), my_corr(x, y)))

print("port_vol_org xy", port_vol_org(0.7, x, y))

# port_vol 方法没有使用每天的组合收益，但是方法二的公式是由组合收益转换成方差和标准差来计算出来的
