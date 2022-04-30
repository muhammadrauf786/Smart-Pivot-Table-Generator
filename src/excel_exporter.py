"""
Day 078 - Smart Pivot Table Generator
src/excel_exporter.py

Exports multi-sheet Excel reports with pivot sheets.
CLI entry point.
"""

import sys
import argparse
import pandas as pd
from pathlib import Path

from .nl_parser import parse_natural_language_to_pivot
from .pivot_engine import execute_pivot_table

def build_multisheet_report(df: pd.DataFrame, queries: list, output_path: Path):
    """Parses and computes multiple pivot tables, writing to separate Excel sheets."""
    columns_list = df.columns.tolist()
    
    # openpyxl writer
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        # Write raw data sheet first
        df.head(100).to_excel(writer, sheet_name="Raw Data Sample", index=False)
        
        for idx, query in enumerate(queries, 1):
            print(f"🧠 Processing Query {idx}: '{query}'...")
            config = parse_natural_language_to_pivot(query, columns_list)
            
            pivot_df = execute_pivot_table(df, config)
            if pivot_df is not None:
                sheet_name = f"Pivot Report {idx}"
                pivot_df.to_excel(writer, sheet_name=sheet_name)
                print(f"✅ Generated and wrote sheet: '{sheet_name}'")
            else:
                print(f"⚠️ Skipped Query {idx} due to failures.")
                
    print(f"🖥️ Multi-sheet report saved to: {output_path}")

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m excel_exporter [csv_path] [queries_separated_by_semicolon]")
        print("Example: python -m excel_exporter data.csv 'revenue by category; sales by month'")
        sys.exit(1)
        
    csv_path = Path(sys.argv[1])
    raw_queries = sys.argv[2]
    
    if not csv_path.exists():
        print(f"❌ File not found: {csv_path}")
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    
    queries = [q.strip() for q in raw_queries.split(";") if q.strip()]
    
    output_excel = csv_path.parent / "smart_pivot_report.xlsx"
    build_multisheet_report(df, queries, output_excel)
    
    print("\n🎉 Report generated successfully!")

if __name__ == "__main__":
    main()
