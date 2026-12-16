import os

ENTRY = """Midnight Cheese-Pull Chips

Ingredients (exactly 3):
1. 2 handfuls of kettle-cooked potato chips
2. 60 g shredded mozzarella
3. 1 teaspoon hot sauce

Pile the chips on a microwave-safe plate and scatter the mozzarella over every chip. Microwave 45-60 seconds, until the cheese bubbles and pulls in long strings. Zigzag the hot sauce over the top and eat straight off the plate while the chips still crackle under gooey, salty, spicy cheese. One plate, no pan, half-asleep proof: two minutes from craving to the last chip."""

assert 1 <= len(ENTRY) <= 600 and ENTRY.strip()  # gate: 1-600 chars

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
