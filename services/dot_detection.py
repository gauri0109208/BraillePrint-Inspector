import cv2


def detect_dots(processed_image):

    # Step 1: Find Connected Components
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
        processed_image,
        connectivity=8
    )

    detected_dots = []

    # Step 2: Filter unwanted noise
    for i in range(1, num_labels):

        x = stats[i, cv2.CC_STAT_LEFT]
        y = stats[i, cv2.CC_STAT_TOP]

        width = stats[i, cv2.CC_STAT_WIDTH]
        height = stats[i, cv2.CC_STAT_HEIGHT]

        area = stats[i, cv2.CC_STAT_AREA]

        # Filter based on component size
        if 20 <= area <= 5000:

            center_x = int(centroids[i][0])
            center_y = int(centroids[i][1])

            detected_dots.append({
                "x": center_x,
                "y": center_y,
                "area": int(area),
                "width": int(width),
                "height": int(height)
            })

    # Step 3: Display results
    print("\nBraille Dot Detection Results")
    print("--------------------------------")

    print("Total Dots Detected:", len(detected_dots))

    print("\nDot Coordinates:")

    for index, dot in enumerate(detected_dots, start=1):
        print(
            f"{index}. ({dot['x']}, {dot['y']})"
        )

    print("\nDetection Status: Completed")

    return detected_dots