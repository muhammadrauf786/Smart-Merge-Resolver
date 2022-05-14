"""
Day 082 - Smart Merge Resolver
src/merge_ai.py

Queries OpenAI to pair orphan keys, outputs verification mappings, and executes pd.merge.
CLI entry point.
"""

import os
import sys
import json
import argparse
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .orphan_detector import isolate_orphan_keys

load_dotenv()

def align_orphan_keys(left_orphans: list, right_orphans: list) -> dict:
    """Queries OpenAI to generate clean pairings for unmatched keys from both sides."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback dictionary mapping for testing
        mapping = {}
        for l in left_orphans:
            for r in right_orphans:
                if l.lower() in r.lower() or r.lower() in l.lower():
                    mapping[l] = r
        return mapping
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an Entity Resolution Assistant.\n"
        "Analyze the unmatched key list from DataFrame A (Left) and DataFrame B (Right).\n"
        "Pair the keys that logically represent the same entity (e.g. 'Apple Inc' to 'Apple', 'IBM' to 'International Business Machines').\n"
        "Return a JSON object containing exactly a single key 'mapping' of { 'left_key': 'right_key' }."
    )
    
    user_prompt = f"Left Orphans:\n{json.dumps(left_orphans)}\n\nRight Orphans:\n{json.dumps(right_orphans)}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content.strip())
        return data.get("mapping", {})
    except Exception as e:
        print(f"⚠️ OpenAI merge mapping alignment failed: {e}")
        return {}

def execute_smart_merge(df_left: pd.DataFrame, df_right: pd.DataFrame, left_on: str, right_on: str, mapping_path: Path) -> pd.DataFrame:
    """Detects orphans, aligns keys via AI, and merges the datasets."""
    left_orphans, right_orphans = isolate_orphan_keys(df_left, df_right, left_on, right_on)
    
    # Check if mapping file exists, otherwise generate
    if mapping_path.exists():
        try:
            mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
        except Exception:
            mapping = {}
    else:
        print(f"🧠 Aligning {len(left_orphans)} left orphans and {len(right_orphans)} right orphans...")
        mapping = align_orphan_keys(left_orphans, right_orphans)
        # Save for manual human review
        mapping_path.write_text(json.dumps(mapping, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"💾 Proposed mappings written to: {mapping_path} (Review before execution).")
        
    # Copy dataframes and apply mappings to unify join keys
    df_left_clean = df_left.copy()
    df_left_clean[left_on] = df_left_clean[left_on].astype(str).map(mapping).fillna(df_left_clean[left_on])
    
    # Perform inner merge
    return pd.merge(df_left_clean, df_right, left_on=left_on, right_on=right_on, how="inner")

def main():
    parser = argparse.ArgumentParser(description="Smart Merge Resolver")
    parser.add_argument("file_left", type=Path, help="Left CSV/JSON file path.")
    parser.add_argument("file_right", type=Path, help="Right CSV/JSON file path.")
    parser.add_argument("--left-on", required=True, help="Join key column in Left dataset.")
    parser.add_argument("--right-on", required=True, help="Join key column in Right dataset.")
    parser.add_argument("--mapping", type=Path, default=Path("merge_mapping.json"), help="Mapping verification file path.")
    parser.add_argument("--output", "-o", type=Path, default=Path("merged_dataset.csv"), help="Output CSV dataset.")
    
    args = parser.parse_args()
    
    df_left = pd.read_csv(args.file_left) if args.file_left.suffix.lower() == ".csv" else pd.read_json(args.file_left)
    df_right = pd.read_csv(args.file_right) if args.file_right.suffix.lower() == ".csv" else pd.read_json(args.file_right)
    
    result_df = execute_smart_merge(df_left, df_right, args.left_on, args.right_on, args.mapping)
    
    result_df.to_csv(args.output, index=False)
    print(f"🎉 Smart merge completed successfully! Saved to: {args.output}")

if __name__ == "__main__":
    main()
