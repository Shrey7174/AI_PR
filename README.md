# AI-Assisted Git PR Review Utility

A lightweight, high-performance CLI utility that analyzes code changes before a merge, identifying database query inefficiencies and architectural inconsistencies while aggressively minimizing LLM token usage.

## ⚙️ Architecture & Strategy
To meet the requirement of minimizing LLM tokens, this utility employs a **Two-Pass Architecture**:
1. **Static Analysis Pass (`static_analyzer.py`)**: Scans the git diff locally using Regex to catch obvious flaws (`SELECT *`, naive N+1 patterns). 
2. **Contextual LLM Pass (`llm_reviewer.py`)**: Forwards the diff and the pre-computed static findings to `gpt-4o-mini`, allowing the LLM to focus purely on complex logical deductions rather than basic syntax scanning.

##  Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repo-link>
   cd pr-review-utility