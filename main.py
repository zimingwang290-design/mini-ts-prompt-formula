"""Writes a one-shot TypeScript prompt formula to entry.txt for a make.fun contest entry."""

import os

MAX_CHARS = 1000

ENTRY_TEXT = "Create a strongly typed [app type] in TypeScript with [state/data layer], clear error handling, unit tests for core logic, and zero placeholder TODOs."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"ENTRY_TEXT length must be between 1 and {MAX_CHARS} characters"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT cannot be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
        
    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
