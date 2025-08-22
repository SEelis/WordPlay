import re

input_file = "nykysuomensanalista2024.txt"
output_file = "customdictionary.txt"

finnish_pattern = re.compile(r'^[a-zA-ZäöÄÖ]+$')

with open(input_file, encoding="utf-8") as fin, open(output_file, "w", encoding="utf-8") as fout:
    next(fin)  # Skip the header line
    for line in fin:
        if not line.strip():
            continue
        word = line.split('\t')[0].strip()
        if finnish_pattern.match(word):
            fout.write(word.upper() + "\n")