
import cv2

image = cv2.imread("images/sample_crack.png")

if image is None:
    print("Error: Image not found!")

else:
    print("Image loaded successfully!")

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blurred_image = cv2.GaussianBlur(gray_image, (7, 7), 0)

    edges = cv2.Canny(blurred_image, 100, 200)

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT, (5, 5)
    )

    closed_edges = cv2.morphologyEx(
        edges,
        cv2.MORPH_CLOSE,
        kernel,
        iterations=2
    )

    contours, hierarchy = cv2.findContours(
        closed_edges.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    result_image = image.copy()

    defect_count = 0

    # Draw green contours and red region labels
    for contour in contours:

        area = cv2.contourArea(contour)

        if area > 100:

            defect_count += 1

            cv2.drawContours(
                result_image,
                [contour],
                -1,
                (0, 255, 0),
                2
            )

            x, y, w, h = cv2.boundingRect(contour)

            cv2.putText(
                result_image,
                f"Region {defect_count}",
                (x, y - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 255),
                1
            )

    # Add title after all contours are drawn
    cv2.putText(
        result_image,
        "Surface Defect Detection",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        result_image,
        f"Candidate Regions: {defect_count}",
        (20, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 0, 0),
        2
    )

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Canny Edge Detection", edges)
    cv2.imshow("Morphological Closing", closed_edges)
    cv2.imshow("Detected Contours", result_image)

    # Save output images
    cv2.imwrite("outputs/crack_edges.png", edges)
    cv2.imwrite("outputs/closed_edges.png", closed_edges)
    cv2.imwrite("outputs/detected_contours.png", result_image)

    # Detection summary
    print("\n----- Detection Summary -----")
    print("Total contours found:", len(contours))
    print("Candidate defect regions:", defect_count)
    print("Detection completed successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
