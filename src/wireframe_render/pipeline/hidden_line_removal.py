class HiddenLineRemoval:
    def __init__(self, vertices_view, triangles):
        self.vertices = vertices_view
        self.triangles = triangles

        self.triangles_data = []

        for idx1, idx2, idx3 in triangles:
            a, b, c = self.vertices[idx1], self.vertices[idx2], self.vertices[idx3]

            # Нормаль к плоскости ABC
            normal = (b - a).cross(c - a).normalized()

            # Уравнение плоскости: n * P = h
            h = normal.dot(a)

            # Bounding Box для Теста 2
            min_x = min(a.x, b.x, c.x)
            min_y = min(a.y, b.y, c.y)
            min_z = min(a.z, b.z, c.z)
            max_x = max(a.x, b.x, c.x)
            max_y = max(a.y, b.y, c.y) # Самая ближняя точка треугольника

            self.triangles_data.append({
                'A': a,
                'B': b,
                'C': c,
                'normal': normal,
                'h': h,
                'bbox': (min_x, max_x, min_y, max_y),
                'min_z': min_z
            })

    def is_inside_2d_projection(self, point, triangle):
        def sign(p1, p2, p3):
            return (p1.x - p3.x) * (p2.y - p3.y) - (p2.x - p3.x) * (p1.y - p3.y)

        a, b, c = triangle['A'], triangle['B'], triangle['C']

        d1 = sign(point, a, b)
        d2 = sign(point, b, c)
        d3 = sign(point, c, a)

        has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
        has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)

        return not (has_neg and has_pos)

    def is_inside_3d_triangle(self, point, triangle):
        a, b, c = triangle['A'], triangle['B'], triangle['C']
        v0 = c - a
        v1 = b - a
        v2 = point - a

        d00 = v0.dot(v0)
        d01 = v0.dot(v1)
        d02 = v0.dot(v2)
        d11 = v1.dot(v1)
        d12 = v1.dot(v2)

        invDenom = 1 / (d00 * d11 - d01 * d01 + 1e-6)
        u = (d11 * d02 - d01 * d12) * invDenom
        v = (d00 * d12 - d01 * d02) * invDenom

        return (u >= -1e-4) and (v >= -1e-4) and (u + v <= 1 + 1e-4)

    def check_edges(self, edges):
        queue = []

        for idx1, idx2 in edges:
            p, q = self.vertices[idx1], self.vertices[idx2]

            if p.z > 0.1 and q.z > 0.1:
                queue.append((p, q))

        for triangle in self.triangles_data:
            next_queue = []

            for p, q in queue:
                # Тест 1
                # Если отрезок целиком перед треугольником
                # Если самые дальние точки отрезка ближе, чем min_z треугольника (- epsilon)
                if max(p.z, q.z) < triangle['min_z'] - 0.01:
                    next_queue.append((p, q))
                    continue

                # Тест 2
                # Пересекаются ли 2Д отрезка и треугольника
                t_min_x, t_max_x, t_min_y, t_max_y = triangle['bbox']
                seg_min_x = min(p.x, q.x)
                seg_max_x = max(p.x, q.x)
                seg_min_y = min(p.y, q.y)
                seg_max_y = max(p.y, q.y)

                if (seg_max_x < t_min_x or seg_min_x > t_max_x or
                    seg_max_y < t_min_y or seg_min_y > t_max_y):
                    next_queue.append((p, q))
                    continue

                # Тест 3
                # Находим t для P + t(Q - P)
                denom = triangle['normal'].dot(q - p)
                t = None

                if abs(denom) > 1e-6:
                    t = (triangle['h'] - triangle['normal'].dot(p)) / denom

                has_intersection = (t is not None) and (0.001 < t < 0.999)

                # Тест 4
                # Не скрыт ли отрезок полностью
                if not has_intersection:
                    # Если отрезок полностью внутри 2Д-проекции и его Z больше
                    mid_point = (p + q) * 0.5

                    if mid_point.z > triangle['min_z']:
                        if self.is_inside_2d_projection(mid_point, triangle):
                            # Отрезок скрыт треугольником
                            continue

                    next_queue.append((p, q))
                    continue

                # Тест 5
                # Проверка, попадает ли точка I внутрь треугольника

                i = p + (q - p) * t

                if self.is_inside_3d_triangle(i, triangle):
                    # Тест 6
                    # Отрезок протыкает треугольник
                    # Та часть, что ближе к камере, видима
                    if p.z > i.z:
                        next_queue.append((p, i))

                    else:
                        next_queue.append((i, q))

                else:
                    # Пересечение с плоскостью есть, но точка пересечения вне треугольника
                    if p.z > triangle['min_z'] and self.is_inside_2d_projection(p, triangle):
                        continue

                    next_queue.append((p, q))

            queue = next_queue

            if not queue:
                break

        return queue
