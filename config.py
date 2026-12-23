"""
Project Configuration and Global Constants for Quant Edge 1.0 (CSE Submission)
"""

import os
import sys
import platform
import numpy as np

# Random seed for determinism across Monte Carlo simulations and bootstraps
RANDOM_SEED = 42

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
DATA_CLEAN_DIR = os.path.join(BASE_DIR, "data", "clean")
DATA_METADATA_DIR = os.path.join(BASE_DIR, "data", "metadata")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
RESULTS_AUDIT_DIR = os.path.join(RESULTS_DIR, "audit")
RESULTS_TABLES_DIR = os.path.join(RESULTS_DIR, "tables")
RESULTS_LOGS_DIR = os.path.join(RESULTS_DIR, "logs")
FIGURES_DIR = os.path.join(BASE_DIR, "figures")
REPORT_DIR = os.path.join(BASE_DIR, "report")

# Fixed 14 CSE Companies (Fixed Universe)
TICKERS = [
    "CARG.N0000",
    "CFIN.N0000",
    "COMB.N0000",
    "DIAL.N0000",
    "HAYL.N0000",
    "HHL.N0000",
    "HNB.N0000",
    "JKH.N0000",
    "LOLC.N0000",
    "MELS.N0000",
    "NDB.N0000",
    "SAMP.N0000",
    "SLTL.N0000",
    "VONE.N0000"
]

# Sector Mapping for 14 CSE Companies
SECTOR_MAP = {
    "CARG.N0000": "Consumer Staples / Food & Beverage",
    "CFIN.N0000": "Diversified Financials",
    "COMB.N0000": "Banking",
    "DIAL.N0000": "Telecommunications",
    "HAYL.N0000": "Diversified Conglomerates",
    "HHL.N0000": "Diversified Conglomerates / Healthcare",
    "HNB.N0000": "Banking",
    "JKH.N0000": "Diversified Conglomerates",
    "LOLC.N0000": "Diversified Financials",
    "MELS.N0000": "Food, Beverage & Tobacco / Conglomerates",
    "NDB.N0000": "Banking",
    "SAMP.N0000": "Banking",
    "SLTL.N0000": "Telecommunications",
    "VONE.N0000": "Capital Goods / Ceramics & Tiles"
}

# Multiscale Dyadic Scales (trading days)
WAVELET_SCALES = [1, 2, 4, 8, 16, 32]
MAX_SCALE_EXPONENT = 5  # 2^5 = 32

# Horizon Return Horizons (trading days)
INVESTIGATION_HORIZONS = [1, 2, 4, 8, 16, 32]
RISK_HORIZONS = [1, 5, 10, 20]

# Risk Parameters
PRIMARY_ALPHA = 0.975  # 97.5% Expected Shortfall
SECONDARY_ALPHA = 0.99  # 99% for 1-day check
LOWER_TAIL_QUANTILES = [0.05, 0.10]

# Monte Carlo Settings
MC_DRAWS_FULL = 200000
MC_DRAWS_FAST = 20000

def get_environment_info():
    """Collect operating environment and package versions."""
    import pandas as pd
    import scipy
    import statsmodels
    import arch
    
    return {
        "python_version": sys.version,
        "platform": platform.platform(),
        "numpy_version": np.__version__,
        "pandas_version": pd.__version__,
        "scipy_version": scipy.__version__,
        "statsmodels_version": statsmodels.__version__,
        "arch_version": arch.__version__,
        "random_seed": RANDOM_SEED
    }
