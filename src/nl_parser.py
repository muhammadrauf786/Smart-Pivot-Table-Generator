"""
Day 078 - Smart Pivot Table Generator
src/nl_parser.py

Translates natural language questions into structured pandas pivot parameters using OpenAI.
"""

import os
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def parse_natural_language_to_pivot(query: str, columns: list) -> dict:
    """Queries OpenAI to map natural language queries to pivot config keys."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Static fallback parameters for testing
        return {
            "index": ["Category"],
            "columns": ["Month"],
            "values": ["Revenue"],
            "aggfunc": "sum"
        }
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a Business Intelligence Analyst Assistant.\n"
        "Translate the user query into a valid configuration for a pandas pivot table.\n"
        f"Available columns list: {json.dumps(columns)}\n\n"
        "Return a JSON object containing exactly these keys:\n"
        "  'index': list of strings (column names to use as index)\n"
        "  'columns': list of strings (column names to use as columns)\n"
        "  'values': list of strings (column names to aggregate)\n"
        "  'aggfunc': string (must be one of: 'sum', 'mean', 'count', 'max', 'min')"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ OpenAI pivot translation failed: {e}")
        return {"index": [], "columns": [], "values": [], "aggfunc": "mean"}
