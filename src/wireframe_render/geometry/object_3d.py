from .vector3 import Vector3


class Object3D:
    def __init__(self):
        self.vertices = []
        self.edges = []
        self.triangles = []

    def load_from_file(self, filename):
        self.vertices = []
        self.edges = []
        self.triangles = []

        with open(filename, 'r') as file:
            lines = file.readlines()

        mode = None

        for line in lines:
            line = line.strip().lower()

            if not line:
                continue

            if line.startswith('#'):
                if 'vertices' in line or 'vertex' in line:
                    mode = 'vertices'

                elif 'edges' in line:
                    mode = 'edges'

                elif 'triangles' in line or 'triangle' in line:
                    mode = 'triangles'

                continue

            parts = line.replace(',', ' ').split()

            if not parts:
                continue

            if mode == 'vertices':
                if len(parts) == 4: # index x y z
                    x, y, z = map(float, parts[1:])

                elif len(parts) == 3: # x, y, z
                    x, y, z = map(float, parts)

                else:
                    continue

                self.vertices.append(Vector3(x, y, z))

            elif mode == 'edges':
                if len(parts) >= 2:
                    idx1 = int(parts[0]) - 1
                    idx2 = int(parts[1]) - 1

                    self.edges.append((idx1, idx2))

            elif mode == 'triangles':
                if len(parts) >= 3:
                    idx1 = int(parts[0]) - 1
                    idx2 = int(parts[1]) - 1
                    idx3 = int(parts[2]) - 1

                    self.triangles.append((idx1, idx2, idx3))

        print(f"Loaded {filename}: {len(self.vertices)} vertices, {len(self.edges)} edges, {len(self.triangles)} triangles")
