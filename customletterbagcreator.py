output_file_path = 'customletterbag.txt'

#lettertile, value, count
letter_data = {
# 1 point
    'A': (1, 10),
    'I': (1, 10),
    'N': (1, 9),
    'T': (1, 9),
    'E': (1, 8),
    'S': (1, 7),

    # 2 points
    'K': (2, 5),
    'L': (2, 5),
    'O': (2, 5),
    'Ä': (2, 5),

    # 3 points
    'U': (3, 4),
    'M': (3, 3),

    # 4 points
    'H': (4, 2),
    'J': (4, 2),
    'P': (4, 2),
    'R': (4, 2),
    'V': (4, 2),
    'Y': (4, 2),

    # 7 points
    'D': (7, 1),
    'Ö': (7, 1),

    # 8 points
    'B': (8, 1),
    'F': (8, 1),
    'G': (8, 1),
    'W': (8, 1),

    # 10 points
    'C': (10, 1),
}

with open(output_file_path, 'w', encoding='utf-8') as outfile:
    for letter in sorted(letter_data.keys(), key=lambda x: x.upper()):
        value, count = letter_data[letter]
        line = f"{letter}{value:02d}{count:02d}"
        outfile.write(line + '\n')