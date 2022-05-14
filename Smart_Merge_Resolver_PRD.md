# Product Requirements Document (PRD)

**Project Title:** Day 082 - Smart Merge Resolver
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** DBAs, Data Scientists.

## 1. Executive Summary & Objective
When joining two dataframes on a string column (like `Company_Name`), slight variations ("Apple Inc" vs "Apple") will cause the merge to fail. The "Smart Merge Resolver" uses AI to create an intermediate mapping table that aligns the disparate join keys, allowing a flawless `pd.merge()`.

## 2. Core Features & Capabilities
- **Orphan Detection:** Attempts a standard inner join. Identifies the "leftover" unmatched keys from both sides.
- **AI Key Alignment:** Feeds the unmatched keys to the LLM to identify logical pairs (e.g., mapping "IBM" to "Intl Business Machines").
- **Merge Execution:** Applies the mapping and completes the join.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pipeline bridging.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_082_Smart_Merge_Resolver/
├── Day_082_Smart_Merge_Resolver_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── orphan_detector.py
│   └── merge_ai.py
└── tests/
    ├── __init__.py
    └── test_merge.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Integration" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Start Smart Merge Resolver`.
  - **Commit 2:** Message: `Add orphan key isolation logic`.
  - **Commit 3:** Message: `Add LLM mapping and final merge execution`.

## 5. Security & Edge Cases
- **False Matches:** The AI might map two similar but distinct companies (e.g., "Target" vs "Target Media"). The script should output the proposed mapping to a JSON file for human review before executing the final merge.
