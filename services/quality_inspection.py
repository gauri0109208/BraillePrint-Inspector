def inspect_quality(recognized_text, expected_word):

    total_cells = len(expected_word)

    correct_cells = sum(
        1 for detected, expected in zip(
            recognized_text.lower(),
            expected_word.lower()
        )
        if detected == expected
    )

    defective_cells = total_cells - correct_cells

    quality = (
        correct_cells / total_cells * 100
        if total_cells > 0 else 0
    )

    return {
        "total_cells": total_cells,
        "valid_cells": correct_cells,
        "invalid_cells": defective_cells,
        "quality_percentage": round(quality, 2)
    }