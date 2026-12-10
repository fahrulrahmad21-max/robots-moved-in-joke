"""One-line joke about robots taking over everyday life.

Writes a single-line joke to /output/entry.txt (1-240 chars gate).
"""

LINE = "My robot vacuum unionized the toaster, filed a formal complaint about my crumbs, and now the house cleans itself while I am the one on probation."

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
