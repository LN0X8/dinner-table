# The Dinner Table Argument Line: write the chosen 87-character line to /output/entry.txt.
SENTENCE = "Pineapple on pizza isn't the crime — calling it 'Hawaiian' like Hawaii asked for it is."

if len(SENTENCE) > 180:
    raise ValueError("entry must be 180 characters or fewer")

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
