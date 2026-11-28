import cv2
import numpy as np

width, height = 960, 540
canvas = np.zeros((height, width, 3), dtype=np.uint8)
open("README.md", "w", encoding="utf-8").write("# Відображення точок датасету на координатній площині\n\nПрограма зчитує координати точок із файлу `DS2.txt`, формує зображення розміром `960×540` пікселів у декартовій системі координат (початок `(0; 0)` у нижньому лівому куті, вісь `Y` спрямована вгору) та зберігає результат у файл `result.png`.\n\n## Використані бібліотеки та методи\n\n* **NumPy (`numpy`)** — `np.zeros((540, 960, 3), dtype=np.uint8)` для створення матриці полотна (чорний фон, формат BGR).\n* **OpenCV (`cv2`)** — `cv2.imwrite()` для збереження зображення у форматі PNG; `cv2.imshow()`, `cv2.waitKey(0)` та `cv2.destroyAllWindows()` для перегляду результату у вікні.\n* **Стандартна бібліотека Python** — `open()`, `split()`, `map(int, ...)` для построкового зчитування та парсингу координат із файлу.\n\n## Хід роботи\n\n1. Створено масив зображення розміром `960×540` пікселів за допомогою `numpy.zeros()`.\n2. Зчитано пари координат `(x, y)` з файлу `DS2.txt` та виконано інверсію вертикальної осі (`540 - 1 - y`) для переходу від екранних координат до декартових.\n3. Позначено відповідні пікселі білим кольором `(255, 255, 255)` і збережено зображення у `result.png` методом `cv2.imwrite()`.\n\n## Результат\n\n![Результат](result.png)\n")
with open("DS2.txt") as file:
    for line in file:
        if not line.strip():
            continue
        x, y = map(int, line.split())
        canvas[height - 1 - y, x] = (255, 255, 255)

cv2.imwrite("result.png", canvas)
cv2.imshow("Pixels", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()