import numpy as np

BRAILLE_MAP = {
    (1,): "a", (1, 2): "b", (1, 4): "c",
    (1, 4, 5): "d", (1, 5): "e",
    (1, 2, 4): "f", (1, 2, 4, 5): "g",
    (1, 2, 5): "h", (2, 4): "i", (2, 4, 5): "j",
    (1, 3): "k", (1, 2, 3): "l",
    (1, 3, 4): "m", (1, 3, 4, 5): "n",
    (1, 3, 5): "o", (1, 2, 3, 4): "p",
    (1, 2, 3, 4, 5): "q", (1, 2, 3, 5): "r",
    (2, 3, 4): "s", (2, 3, 4, 5): "t",
    (1, 3, 6): "u", (1, 2, 3, 6): "v",
    (2, 4, 5, 6): "w", (1, 3, 4, 6): "x",
    (1, 3, 4, 5, 6): "y", (1, 3, 5, 6): "z"
}

EXPECTED_WORD = "hello"

EXPECTED_PATTERNS = {
    character: pattern
    for pattern, character in BRAILLE_MAP.items()
}

def compare_dot_patterns(expected_pattern, detected_pattern):

    expected_dots = set(expected_pattern)
    detected_dots = set(detected_pattern)

    missing_dots = sorted(expected_dots - detected_dots)
    extra_dots = sorted(detected_dots - expected_dots)

    return {
        "missing_dots": missing_dots,
        "extra_dots": extra_dots
    }
def cluster_coordinates(values, threshold):
    groups = []

    for value in sorted(values):
        if not groups or value - np.mean(groups[-1]) > threshold:
            groups.append([value])
        else:
            groups[-1].append(value)

    return [np.mean(group) for group in groups]


def recognize_braille(blobs, expected_word=EXPECTED_WORD):
    expected_word = expected_word.lower().strip()

    if not expected_word.isalpha():
        raise ValueError("Expected word must contain only English letters.")

    if len(blobs) == 0:
        return "", []


    points = [
        (float(blob[1]), float(blob[0]))
        for blob in blobs
    ]

    # Identify three horizontal Braille rows
    row_centers = cluster_coordinates(
        [y for x, y in points], 60
    )

    if len(row_centers) != 3:
        print("Error: Could not identify three rows.")
        return "", []

    # Group columns belonging to individual cells.
    x_groups = cluster_coordinates(
        [x for x, y in points], 150
    )

    result = []
    cell_results = []

    for index, cell_x in enumerate(x_groups):

        cell_points = [
            (x, y) for x, y in points
            if abs(x - cell_x) <= 70
        ]

        # Find left and right column positions
        cell_columns = cluster_coordinates(
            [x for x, y in cell_points], 40
        )

        dots = []

        for x, y in cell_points:

            row = int(np.argmin(
                np.abs(np.array(row_centers) - y)
            ))

            if len(cell_columns) == 1:
                column = 0
            else:
                column = int(np.argmin(
                    np.abs(np.array(cell_columns) - x)
                ))

            dot_number = row + 1 if column == 0 else row + 4

            dots.append(dot_number)

        pattern = tuple(sorted(set(dots)))

        character = BRAILLE_MAP.get(pattern, "?")

        # Compare expected and detected dots
        dot_comparison = compare_dot_patterns(
            expected_pattern=EXPECTED_PATTERNS[EXPECTED_WORD[index]],
            detected_pattern=pattern
        )

        missing_dots = dot_comparison["missing_dots"]
        extra_dots = dot_comparison["extra_dots"]

        expected_character = expected_word[index]
        expected_pattern = EXPECTED_PATTERNS[expected_character]
        status = (
            "CORRECT"
            if pattern == expected_pattern
            else "DEFECT"
        )

        print("\n--------------------------")
        print("Braille Cell:", index + 1)
        print("Expected Character:", expected_character)
        print("Expected Pattern:", expected_pattern)
        print("Detected Pattern:", pattern)
        print("Recognized Character:", character)
        print("Pattern Status:", status)
        print("Missing Dots:", missing_dots)
        print("Extra Dots:", extra_dots)
        cell_results.append({
            "cell": index + 1,
            "expected_character": expected_character,
            "expected_pattern": list(expected_pattern),
            "detected_pattern": list(pattern),
            "recognized_character": character,
            "missing_dots": missing_dots,
            "extra_dots": extra_dots,
            "status": status
    })
        result.append(character)

    return "".join(result), cell_results
