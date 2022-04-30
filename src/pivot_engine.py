"""
Day 078 - Smart Pivot Table Generator
src/pivot_engine.py

Validates column existence and aggregates dataset into pandas pivot tables.
"""

import pandas as pd
from typing import Optional

ALLOWED_AGGFUNCS = ["sum", "mean", "count", "max", "min"]

def execute_pivot_table(df: pd.DataFrame, config: dict) -> Optional[pd.DataFrame]:
    """Validates parameters and builds pivot table."""
    index_cols = [c for c in config.get("index", []) if c in df.columns]
    column_cols = [c for c in config.get("columns", []) if c in df.columns]
    value_cols = [c for c in config.get("values", []) if c in df.columns]
    
    aggfunc = config.get("aggfunc", "mean").lower()
    if aggfunc not in ALLOWED_AGGFUNCS:
        print(f"🚨 Invalid aggregation: '{aggfunc}'. Defaulting to 'mean'.")
        aggfunc = "mean"
        
    if not index_cols and not column_cols:
        print("❌ Error: Pivot table requires at least an index or columns parameter.")
        return None
        
    try:
        pivot_df = pd.pivot_table(
            df,
            values=value_cols if value_cols else None,
            index=index_cols if index_cols else None,
            columns=column_cols if column_cols else None,
            aggfunc=aggfunc
        )
        return pivot_df
    except Exception as e:
        print(f"⚠️ Failed to calculate pivot table: {e}")
        return None
