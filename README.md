# PNG Overlay Utility 🖼️

Python utility that uses **NumPy** and **OpenCV** to overlay transparent PNG images onto a background.

## Features

- Overlay PNG images with alpha transparency onto any background image.
- Handle partial and out-of-bounds placement safely.
- Command-line interface for quick image composition.
- Python API for programmatic use.

## 📊 Sample Result

| Background                       | Foreground                       | Result                           |
| :------------------------------- | :------------------------------- | :------------------------------- |
| ![background](./examples/bg.png) | ![foreground](./examples/fg.png) | ![result](./examples/output.png) |

## 💻 Usage

### **Prerequisites**

```bash
pip install -r requirements.txt
```

### **Run from Terminal**

You can run the script directly by providing the paths to your images:

```bash
python overlay.py --bg examples/bg.png --fg examples/fg.png --x 0 --y 0 --show
```

---

### **Arguments**

| Argument | Description                             | Default      |
| :------- | :-------------------------------------- | :----------- |
| `--bg`   | **(Required)** Path to background image | N/A          |
| `--fg`   | **(Required)** Path to foreground PNG   | N/A          |
| `--x`    | X-coordinate for the top-left corner    | `0`          |
| `--y`    | Y-coordinate for the top-left corner    | `0`          |
| `--out`  | Name of the saved result file           | `output.png` |
| `--show` | Display the result in a popup window    | `False`      |

### Python API

```python
import cv2
from overlay import overlay

bg_img = cv2.imread('background.jpg')
fg_img = cv2.imread('foreground.png', cv2.IMREAD_UNCHANGED)

result = overlay(bg_img, fg_img, x=50, y=50)
cv2.imwrite('output.png', result)
```

## Authors

- Made with 💻 and ☕ by [@udham2511](https://www.github.com/udham2511)

## 📜 License

This project is open-source and available under the **MIT License**.
