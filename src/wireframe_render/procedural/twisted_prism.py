import math


def generate_twisted_prism(filename="custom.dat", segments=30, height=4.0, width=1.0, total_twist=360):
    """
    Генерирует закрученную прямоугольную призму (сверло/винтовая колонна).
    segments: количество этажей.
    total_twist: на сколько градусов закручивается от низа до верха.
    """
    vertices = []
    edges = []
    faces = []

    # Половина ширины для расчетов
    w = width / 2.0

    # Базовый квадрат (в локальных координатах до поворота)
    # 0: (-w, -w), 1: (w, -w), 2: (w, w), 3: (-w, w)
    base_offsets = [(-w, -w), (w, -w), (w, w), (-w, w)]

    # 1. Генерация вершин по слоям
    for i in range(segments + 1):
        # Процент высоты (0.0 до 1.0)
        progress = i / segments

        # Текущая высота Z
        z = (progress - 0.5) * height  # Центрируем по Z (от -H/2 до H/2)

        # Текущий угол поворота (в радианах)
        angle = math.radians(progress * total_twist)
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)

        # Создаем 4 вершины для текущего слоя (сечения)
        for ox, oy in base_offsets:
            # Поворот точки (ox, oy) вокруг Z
            rx = ox * cos_a - oy * sin_a
            ry = ox * sin_a + oy * cos_a
            vertices.append((rx, ry, z))

    # 2. Генерация граней и ребер
    # В каждом сегменте соединяем слой i со слоем i+1
    for i in range(segments):
        base_curr = i * 4
        base_next = (i + 1) * 4

        for k in range(4):
            # Индексы вершин текущего квадрата и следующего
            # k - угол (0,1,2,3), next_k - следующий угол (для замыкания квадрата)
            next_k = (k + 1) % 4

            c1 = base_curr + k  # Current layer, corner k
            c2 = base_curr + next_k  # Current layer, corner k+1
            n1 = base_next + k  # Next layer, corner k
            n2 = base_next + next_k  # Next layer, corner k+1

            # --- Ребра ---
            # Вертикальные
            edges.append((c1, n1))
            # Горизонтальные
            edges.append((c1, c2))
            # Добавим верхний ободок для последнего сегмента отдельно

            # --- Грани (Боковые стенки) ---
            # Квадрат c1-c2-n2-n1 разбиваем на 2 треугольника
            faces.append((c1, n1, c2))
            faces.append((c2, n1, n2))

    # Добавляем ребра самого верхнего слоя (крышки), так как цикл их не закрыл
    top_base = segments * 4
    for k in range(4):
        nk = (k + 1) % 4
        edges.append((top_base + k, top_base + nk))

    # --- Крышки (Top and Bottom Caps) ---
    # Чтобы тело было замкнутым (для Теста 2 и 4)

    # Нижняя крышка (индексы 0, 1, 2, 3)
    # Нормаль должна смотреть вниз, порядок вершин важен (0-2-1, 0-3-2)
    faces.append((0, 2, 1))
    faces.append((0, 3, 2))

    # Верхняя крышка (индексы последние 4)
    t0 = segments * 4
    t1 = t0 + 1
    t2 = t0 + 2
    t3 = t0 + 3
    # Нормаль вверх
    faces.append((t0, t1, t2))
    faces.append((t0, t2, t3))

    with open(filename, "w") as f:
        f.write("# Vertices\n")
        for idx, (x, y, z) in enumerate(vertices):
            f.write(f"{idx + 1} {x:.4f} {y:.4f} {z:.4f}\n")

        f.write("\n# Edges\n")
        for (s, e) in edges:
            f.write(f"{s + 1} {e + 1}\n")

        f.write("\n# Triangles\n")
        for (v1, v2, v3) in faces:
            f.write(f"{v1 + 1} {v2 + 1} {v3 + 1}\n")

    print(f"Файл {filename} создан: {len(vertices)} вершин, {len(faces)} граней.")


if __name__ == "__main__":
    generate_twisted_prism()
