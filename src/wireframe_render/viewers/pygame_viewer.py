from importlib.resources import as_file, files

import pygame

from ..geometry import Object3D, Vector3
from ..pipeline import Camera, HiddenLineRemoval


def main(width: int = 800, height: int = 600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Каркасная модель')
    clock = pygame.time.Clock()

    models = files("wireframe_render").joinpath(
        "assets",
        "models",
    )

    cube = Object3D()

    with as_file(models.joinpath("cube.dat")) as path:
        cube.load_from_file(path)

    custom_obj = Object3D()

    with as_file(models.joinpath("custom.dat")) as path:
        custom_obj.load_from_file(path)

    current_obj = cube

    camera = Camera(rho=250.0, phi=90.0, theta=45.0, dist_screen=600.0)

    font = pygame.font.SysFont('Arial', 18)

    show_triangles = True
    hlr_active = False

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_SPACE:
                    current_obj = custom_obj if current_obj == cube else cube

                elif event.key == pygame.K_f:
                    show_triangles = not show_triangles

                elif event.key == pygame.K_h:
                    hlr_active = not hlr_active

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            camera.move(0, 0, 2)
        if keys[pygame.K_RIGHT]:
            camera.move(0, 0, -2)
        if keys[pygame.K_UP]:
            camera.move(0, 2, 0)
        if keys[pygame.K_DOWN]:
            camera.move(0, -2, 0)
        if keys[pygame.K_w]:
            camera.move(-1, 0, 0)
        if keys[pygame.K_s]:
            camera.move(1, 0, 0)

        screen.fill((30, 30, 30))

        view_matrix = camera.get_matrix()

        # Видовое преобразование V = V_world * ViewMatrix
        verts_view = [Vector3.mul_vec_mat(v, view_matrix) for v in current_obj.vertices]
        projected = []

        for v in verts_view:
            # Перспективное преобразование X = d * x / z
            if v.z > 0.1:  # Отсечение того, что за камерой (z > 0)
                # x_screen = d * x / z
                x_proj = camera.d * v.x / v.z
                y_proj = camera.d * v.y / v.z

                # Перевод в экранные координаты
                # Y инвертируем, т.к. в Pygame Y растет вниз
                x_screen = width // 2 + int(x_proj)
                y_screen = height // 2 - int(y_proj)

                projected.append((x_screen, y_screen))

            else:
                projected.append(None)

        # До ребер, чтобы ребра лежали "поверх"
        if show_triangles:
            s = pygame.Surface((width, height), pygame.SRCALPHA)

            sorted_triangles = []
            for triangle in current_obj.triangles:
                idx1, idx2, idx3 = triangle

                v1, v2, v3 = verts_view[idx1], verts_view[idx2], verts_view[idx3]
                avg_z = (v1.z + v2.z + v3.z) / 3
                sorted_triangles.append((avg_z, triangle))

            sorted_triangles.sort(key=lambda x: x[0], reverse=True)  # от дальнего к ближнему

            for z_value, triangle in sorted_triangles:
                p1, p2, p3 = projected[triangle[0]], projected[triangle[1]], projected[triangle[2]]

                if p1 is not None and p2 is not None and p3 is not None:
                    pygame.draw.polygon(s, (50, 100, 150, 50), [p1, p2, p3])

            screen.blit(s, (0, 0))

        final_segments = []

        if hlr_active:
            hlr = HiddenLineRemoval(verts_view, current_obj.triangles)
            final_segments = hlr.check_edges(current_obj.edges)

        else:
            for idx1, idx2 in current_obj.edges:
                v1, v2 = verts_view[idx1], verts_view[idx2]

                if v1.z > 0.1 and v2.z > 0.1:
                    final_segments.append((v1, v2))

        line_color = (0, 255, 0) if hlr_active else (200, 200, 200)

        for p, q in final_segments:
            def proj(point):
                if point.z <= 0.1:
                    return None

                return width // 2 + int(camera.d * point.x / point.z), height // 2 - int(camera.d * point.y / point.z)

            p1 = proj(p)
            p2 = proj(q)

            if p1 is not None and p2 is not None:
                pygame.draw.line(screen, line_color, p1, p2, 2)

        info_text = [
            f'Object: {"Cube" if current_obj == cube else "Custom"} (SPACE to switch)',
            f'Rho (Dist): {camera.rho:.2f} (W/S)',
            f'Phi (Vert): {camera.phi:.2f} (Up/Down)',
            f'Theta (Horz): {camera.theta:.2f} (Left/Right)',
            f'Triangles: {len(current_obj.triangles)} (F to show/hide fill)',
            f'HLR: {"ON" if hlr_active else "OFF"} (H to ON/OFF)',
            f'Segments: {len(final_segments)}'
        ]

        for i, line in enumerate(info_text):
            text_surf = font.render(line, True, (255, 255, 255))
            screen.blit(text_surf, (10, 10 + i * 20))

        pygame.display.flip()
        clock.tick(60 if not hlr_active or current_obj == cube else 0)

    pygame.quit()


if __name__ == '__main__':
    main()
