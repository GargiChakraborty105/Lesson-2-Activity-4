import cv2
import matplotlib.pyplot as plt

print("🖼️ Loading image...")

image = cv2.imread("example.jpg")

if image is None:
    print("❌ Unable to load the image.")
else:
    print("✅ Image loaded successfully.")

    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    height, width, _ = image_rgb.shape

    top_left = (220, 60)
    bottom_right = (410, 220)

    cv2.rectangle(
        image_rgb,
        top_left,
        bottom_right,
        (255, 255, 0),
        3
    )

    center_x = (top_left[0] + bottom_right[0]) // 2
    center_y = (top_left[1] + bottom_right[1]) // 2

    cv2.circle(
        image_rgb,
        (center_x, center_y),
        12,
        (0, 255, 0),
        -1
    )

    cv2.putText(
        image_rgb,
        "Highlighted Leaf Cluster",
        (170, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        image_rgb,
        "Center Point",
        (center_x - 50, center_y + 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2,
        cv2.LINE_AA
    )

    arrow_start = (width - 40, 20)
    arrow_end = (width - 40, height - 20)

    cv2.arrowedLine(
        image_rgb,
        arrow_start,
        arrow_end,
        (255, 0, 255),
        3,
        tipLength=0.04
    )

    cv2.arrowedLine(
        image_rgb,
        arrow_end,
        arrow_start,
        (255, 0, 255),
        3,
        tipLength=0.04
    )

    cv2.putText(
        image_rgb,
        f"Height: {height}px",
        (width - 220, height // 2),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 255),
        2,
        cv2.LINE_AA
    )

    cv2.putText(
        image_rgb,
        f"Width: {width}px",
        (width // 2 - 80, height - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 0),
        2,
        cv2.LINE_AA
    )

    print("🌿 Highlighting the yellow leaf cluster...")
    print(f"📏 Image Size: {width} x {height} pixels")

    plt.figure(figsize=(10, 6))
    plt.imshow(image_rgb)
    plt.title("Leaf Image Analysis")
    plt.axis("off")
    plt.show()

    print("✅ Analysis complete!")