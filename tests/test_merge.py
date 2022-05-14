import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from orphan_detector import isolate_orphan_keys
from merge_ai import execute_smart_merge

def test_orphan_isolation():
    df_l = pd.DataFrame({"Company": ["Apple Inc", "Google"]})
    df_r = pd.DataFrame({"Name": ["Apple", "Microsoft"]})
    
    l_orphans, r_orphans = isolate_orphan_keys(df_l, df_r, "Company", "Name")
    
    assert "Apple Inc" in l_orphans
    assert "Google" in l_orphans
    assert "Apple" in r_orphans
    assert "Microsoft" in r_orphans

def test_execute_smart_merge(tmp_path):
    df_l = pd.DataFrame({"Company": ["Apple Inc", "Google"], "Sales": [100, 200]})
    df_r = pd.DataFrame({"Name": ["Apple", "Google"], "HQ": ["CA", "CA"]})
    
    mapping_file = tmp_path / "test_mapping.json"
    
    # Apple Inc should resolve to Apple using fallback code logic
    merged = execute_smart_merge(df_l, df_r, "Company", "Name", mapping_file)
    
    assert len(merged) == 2
    assert "HQ" in merged.columns
    assert "CA" in merged["HQ"].values
