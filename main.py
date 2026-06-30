import sys
from src.git_extractor import get_git_diff
from src.static_analyzer import run_static_analysis
from src.llm_reviewer import get_llm_review

def main():
    print(" Initializing AI-Assisted PR Review...\n")
    
    target_branch = sys.argv[1] if len(sys.argv) > 1 else "main"
    print(f" Extracting git diff against '{target_branch}'...")
    diff = get_git_diff(target_branch)

    if not diff:
        print("No diff found. Make sure you are in a git repository and have unmerged commits.")
        sys.exit(1)

    print(" Running static analysis (Token optimization pass)...")
    static_findings = run_static_analysis(diff)

    print(" Sending relevant context to LLM for deep review...\n")
    review_markdown = get_llm_review(diff, static_findings)

    print("="*60)
    print(review_markdown)
    print("="*60)

    # Output to file as required by the assignment
    with open("sample_output.md", "w") as f:
        f.write(review_markdown)
    print("\n Review successfully saved to 'sample_output.md'")

if __name__ == "__main__":
    main()