# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Expected price forecasting with model backtesting and ensemble weights."""

from .backtest import BacktestResult, run_backtest
from .ensemble import EnsembleForecast, forecast_with_weighted_models
from .models import (
    APTMacroFactorModel,
    CAPMModel,
    FamaFrenchFactorModel,
    GordonGrowthModel,
    ModelContext,
    ResidualIncomeModel,
    default_models,
)

__all__ = [
    "APTMacroFactorModel",
    "BacktestResult",
    "CAPMModel",
    "FamaFrenchFactorModel",
    "EnsembleForecast",
    "GordonGrowthModel",
    "ModelContext",
    "ResidualIncomeModel",
    "default_models",
    "forecast_with_weighted_models",
    "run_backtest",
]
