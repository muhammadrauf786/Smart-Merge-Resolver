"""
Day 082 - Smart Merge Resolver
src/orphan_detector.py

Identifies unmatched keys (orphans) from left and right dataframes before merging.
"""

import pandas as pd
from typing import Tuple, List

def isolate_orphan_keys(df_left: pd.DataFrame, df_right: pd.DataFrame, left_on: str, right_on: str) -> Tuple[List[str], List[str]]:
    """
    Performs standard sets comparison to find keys present in left but not in right, and vice versa.
    Returns left orphan list and right orphan list.
    """
    left_keys = set(df_left[left_on].dropna().astype(str).unique())
    right_keys = set(df_right[right_on].dropna().astype(str).unique())
    
    left_orphans = list(left_keys - right_keys)
    right_orphans = list(right_keys - left_keys)
    
    return left_orphans, right_orphans
