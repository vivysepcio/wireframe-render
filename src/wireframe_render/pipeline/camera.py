from ..geometry import Matrix4


class Camera:
    def __init__(self, rho = 10.0, phi = 0.0, theta = 0.0, dist_screen = 500.0):
        self.rho = rho
        self.phi = phi
        self.theta = theta
        self.d = dist_screen

    def move(self, d_rho, d_phi, d_theta):
        self.rho = max(1.0, self.rho + d_rho)
        self.phi = (self.phi + d_phi) % 360
        self.theta = (self.theta + d_theta) % 360

    def get_matrix(self):
        return Matrix4.get_view_matrix(self.rho, self.phi, self.theta)
