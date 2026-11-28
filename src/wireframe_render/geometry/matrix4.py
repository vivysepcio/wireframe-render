import math


class Matrix4:
    def __init__(self, data=None):
        if data:
            self.m = data
        else:
            self.m = [[0.0]*4 for i in range(4)]

    @staticmethod
    def get_view_matrix(rho, phi, theta):
        rho_rad = math.radians(rho)
        phi_rad = math.radians(phi)
        theta_rad = math.radians(theta)

        sin_t = math.sin(theta_rad)
        cos_t = math.cos(theta_rad)
        sin_p = math.sin(phi_rad)
        cos_p = math.cos(phi_rad)

        # Создается матрица согласно видовым преобразованиям через матрицу V
        # Xe = pho * sin(phi) * cos(theta)
        # Ye = pho * sin(phi) * sin(theta)
        # Ze = pho * cos(phi)
        # Перенос начала из O в E
        # T = [
        #     [  1   0   0 0 ]
        #     [  0   1   0 0 ]
        #     [  0   0   1 0 ]
        #     [-Xe -Ye -Ze 1 ]
        # ]
        #
        # Поворот вокруг оси Z (ось Y совпадает с горизонтальной OE,
        # ось X - перпендикулярна OE
        # Rz = [
        #     [  cos(theta) cos(theta) 0 ]
        #     [ -cos(theta) sin(theta) 0 ]
        #     [           0          0 1 ]
        # ]
        #
        # Поворот вокруг оси X (ось Z должна совпадать по направлению с EO)
        # Rx = [
        #     [ 1           0           0 ]
        #     [ 0 -cos(theta) -sin(theta) ]
        #     [ 0  sin(theta) -cos(theta) ]
        # ]
        #
        # Изменение направления оси X
        # Myz = [
        #     [ -1 0 0 ]
        #     [  0 1 0 ]
        #     [  0 0 1 ]
        # ]
        #
        # Итоговая матрица

        return Matrix4([
            [-sin_t, -cos_p * cos_t, -sin_p * cos_t, 0],
            [ cos_t, -cos_p * sin_t, -sin_p * sin_t, 0],
            [     0,          sin_p,         -cos_p, 0],
            [     0,              0,        rho_rad, 1]
        ])
