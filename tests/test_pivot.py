import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pivot_engine import execute_pivot_table

def test_pivot_engine_standard():
    df = pd.DataFrame({
        "Category": ["A", "A", "B", "B"],
        "Month": ["Jan", "Feb", "Jan", "Feb"],
        "Revenue": [10, 20, 30, 40]
    })
    
    config = {
        "index": ["Category"],
        "columns": ["Month"],
        "values": ["Revenue"],
        "aggfunc": "sum"
    }
    
    pivot_df = execute_pivot_table(df, config)
    
    assert pivot_df is not None
    assert pivot_df.loc["A", "Jan"] == 10
    assert pivot_df.loc["B", "Feb"] == 40

def test_pivot_invalid_agg():
    df = pd.DataFrame({
        "Category": ["A", "A"],
        "Revenue": [10, 20]
    })
    
    # Should fallback to 'mean' on invalid aggfunc (e.g. 'eval')
    config = {
        "index": ["Category"],
        "values": ["Revenue"],
        "aggfunc": "invalid_function"
    }
    
    pivot_df = execute_pivot_table(df, config)
    assert pivot_df is not None
    assert pivot_df.loc["A", "Revenue"] == 15.0 # mean of 10 and 20
