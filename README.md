> 🚀 **free trading signals — daily picks** — [start here](https://194-242-56-10.sslip.io/m/gh)

# SAGE Price Model

> A financial engineering project that calculates the expected stock price after 252 trading days by **weighting forecasts from different financial models according to their historical validation errors**

## Project Overview

SAGE Price Model is a research project that combines forecasts from **five financial models with different assumptions** instead of relying on a single forecasting model.

Each model evaluates the same stock from a different perspective. The final expected stock price is then calculated by giving higher weight to models that had smaller errors in historical validation.

```text
종목·시장·거시 데이터
        ↓
5개 모형의 개별 예상주가 계산
        ↓
과거 시점별 252거래일 후 실제가격과 비교
        ↓
모형별 평균 상대오차 계산
        ↓
오차의 역수로 가중치 산정
        ↓
가중평균 기대주가 산출
        ↓
과거 결합오차를 이용해 가격 범위 제시
```

The key point of this project is not simply averaging several models. Instead, it **recalculates weights at each point in time using only forecasts whose actual outcomes were confirmed in the past**.

## Research Question

> If forecasting models that use different information—such as market risk, macroeconomic variables, dividends, and accounting assumptions—are combined according to their historical validation performance, can they produce a more stable expected stock price than a single model?

## Prediction Target

The default prediction target is each stock's **adjusted close after 252 trading days**.

Price data can be entered from Yahoo Finance or CSV. For Korean stocks, the market indicator is `^KS11`; for other stocks, `^GSPC` is used as the default market indicator.

## The Five Models Used

### 1. CAPM

Estimates beta from the historical return relationship between the stock and the market and reflects the market excess return.

### 2. Fama-French-style three-factor model

Regresses the market excess return with size and value factors added.

This project uses the following ETF return differences as **proxies**, not official Korean SMB and HML data:

- Size factor: `IWM - SPY`
- Value factor: `IVE - IVW`

Therefore, these results should not be interpreted as empirical results from the formal Fama-French three-factor model.

### 3. APT-style macroeconomic factor model

Estimates the relationship between the following variables and the stock's excess return:

- Market excess return
- Change in the US 10-year Treasury yield indicator `^TNX`
- Return on the KRW/USD exchange rate `KRW=X`

### 4. Dividend Discount Model (DDM)

Calculates value using recent dividends and the dividend growth rate. If dividend data is unavailable, a default dividend yield assumption is used.

### 5. Residual Income Model (RIM)

Uses book value and return on equity (ROE).

In the default run, financial statements are not collected automatically, so some book value and ROE inputs may be replaced with assumed values. If needed, they can be entered directly via CLI arguments.

## Performance-Based Weighting

After securing the first 3 years of prices, past forecasts are validated by moving the reference date in 252-trading-day intervals.

The relative error for each model is calculated as follows.

```text
상대오차 = |실제 주가 - 모형 예상주가| / 기준일 주가
```

The model score is calculated as the inverse of the mean relative error.

```text
모형 점수 = 1 / (평균 상대오차 + ε)
```

The scores of the five models are normalized so that their sum equals 1, producing the final weights.

```text
모형 비중 = 모형 점수 / 다섯 모형 점수의 합
```

The final expected stock price is as follows.

```text
최종 기대주가 = Σ(모형별 예상주가 × 모형 비중)
```

In other words, a model with a smaller relative error in historical validation has a greater influence on the final expected stock price.

## Point-in-Time Validation Principle

When evaluating historical combined forecasts, weights are recalculated using **only forecasts whose actual outcomes were already confirmed before that reference date**.

At the first validation point, there are no available historical errors, so the five models are combined with equal weights.

This structure is intended to prevent future outcomes from being used when determining weights at past points.

## Expected Price Range

Rather than presenting only a final value, lower and upper bounds are calculated together using historical combined forecast errors.

For historical combined forecasts, the following error is calculated.

```text
|실제 주가 - 결합 예상주가| / |결합 예상주가|
```

The **80th percentile** of this error is added to and subtracted from the final expected stock price to create the price range.

However, `0.80` is a setting value, and because the sample size is small, it should not be interpreted as a statistically validated 80% confidence interval.

## How to Run

```bash
pip install -r requirements.txt

# 합성 데이터로 실행
python -m stock_range_model.cli --synthetic

# 실제 종목
python -m stock_range_model.cli --ticker 005930.KS

# 테스트
python -m unittest discover -s tests -v
```

## Project Structure

```text
sage-price-model/
├── README.md
├── PROJECT_SPEC.md
├── stock_range_model/
│   ├── models.py
│   ├── backtest.py
│   ├── ensemble.py
│   └── ...
├── notebooks/
├── tests/
├── requirements.txt
└── requirements-jupyter.txt
```

The core implementation can be found in the following files.

- `stock_range_model/models.py` : individual financial models
- `stock_range_model/backtest.py` : historical point-in-time validation
- `stock_range_model/ensemble.py` : performance-based weighting and combination

## Main Outputs

Execution results are saved in `outputs/` and are designed to show the following:

- Final expected stock price and price range
- Expected stock price for each of the five models
- Performance-based weight for each model
- Comparison of expected and actual stock prices at past points
- Number of available historical comparisons at each validation point

## Limitations

The current implementation has the following limitations:

- Yahoo Finance adjusted close may be re-adjusted for later dividends and splits, so it is not fully point-in-time data.
- Size and value factors are ETF-based proxies, not official Fama-French factor data.
- `^TNX` is not a rigorous risk-free rate source for Korean stocks.
- Book value and ROE in the Residual Income Model use some assumed values in the default run.
- Validation in 252-trading-day units results in a small number of historical validation samples.
- Current results should not be interpreted as generalized out-of-sample performance or actual trading performance.

## Future Improvements

- Secure point-in-time source data
- Apply risk-free rates and official factor data suitable for the Korean market
- 더 많은 종목·기간을 이용한 표본외 검증
- 기준모형과의 비교
- 거래비용을 포함한 투자전략 관점의 평가
- 시장 국면별 모형 가중치 안정성 분석

## 유의사항

본 프로젝트는 학습 및 연구 목적이며 특정 종목의 매수·매도를 권유하거나 미래 수익을 보장하지 않습니다.



---

### 📡 Signals & updates

- **free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
- Daily picks, fresh setups. [Open →](https://194-242-56-10.sslip.io/m/gh)
