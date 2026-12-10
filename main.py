import os

ENTRY = "65% chance: Bitcoin closes 2027 above $150,000, and the first treasury to cross $1 billion in 2027 belongs to an AI agent, not a company."

assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
