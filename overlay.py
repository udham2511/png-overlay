import numpy as np
import cv2
import argparse
import sys


def overlay(background, foreground, x, y):
    """
    Overlays a foreground image (with alpha) onto a background image
    at coordinates (x, y), handling out-of-bounds positioning.
    """
    bg_h, bg_w = background.shape[:2]
    fg_h, fg_w = foreground.shape[:2]

    # Calculate overlapping boundaries
    x1, y1 = max(x, 0), max(y, 0)
    x2, y2 = min(x + fg_w, bg_w), min(y + fg_h, bg_h)

    fg_x1, fg_y1 = max(-x, 0), max(-y, 0)
    fg_x2, fg_y2 = fg_x1 + (x2 - x1), fg_y1 + (y2 - y1)

    # Check if there is any overlap
    if x1 >= x2 or y1 >= y2:
        print("Warning: Foreground is completely outside background boundaries.")
        return background

    # Extract subsections
    bg_sub = background[y1:y2, x1:x2]
    fg_sub = foreground[fg_y1:fg_y2, fg_x1:fg_x2]

    # Check for alpha channel
    if fg_sub.shape[2] < 4:
        # If no alpha, just perform a simple replacement
        background[y1:y2, x1:x2] = fg_sub[:, :, :3]
    else:
        # Perform Alpha Blending
        alpha = fg_sub[:, :, 3:4] / 255.0
        blended = (fg_sub[:, :, :3] * alpha + bg_sub * (1 - alpha)).astype(np.uint8)
        background[y1:y2, x1:x2] = blended

    return background


def main():
    parser = argparse.ArgumentParser(
        description="Overlay a PNG with transparency onto another image."
    )

    # Arguments
    parser.add_argument("--bg", required=True, help="Path to the background image")
    parser.add_argument(
        "--fg", required=True, help="Path to the foreground (PNG) image"
    )
    parser.add_argument("--x", type=int, default=0, help="X coordinate for overlay")
    parser.add_argument("--y", type=int, default=0, help="Y coordinate for overlay")
    parser.add_argument(
        "--out", default="output.png", help="Output filename (default: output.png)"
    )
    parser.add_argument(
        "--show", action="store_true", help="Display the result in a window"
    )

    args = parser.parse_args()

    # Load images
    bg_img = cv2.imread(args.bg)
    fg_img = cv2.imread(args.fg, cv2.IMREAD_UNCHANGED)

    if bg_img is None:
        print(f"Error: Could not load background image from {args.bg}")
        sys.exit(1)
    if fg_img is None:
        print(f"Error: Could not load foreground image from {args.fg}")
        sys.exit(1)

    # Process
    result = overlay(bg_img, fg_img, args.x, args.y)

    # Save and Show
    cv2.imwrite(args.out, result)
    print(f"Success! Image saved to {args.out}")

    if args.show:
        cv2.imshow("Result", result)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
