# Wireframe Renderer

An experimental Python graphics project implementing 3D wireframe rendering, custom linear algebra, perspective projection, procedural geometry generation, and experimental hidden line removal.

## Features

- Custom three-dimensional vector algebra.
- Custom 4×4 transformation matrices.
- Camera movement and view transformations.
- Perspective projection.
- Wireframe rendering of three-dimensional models.
- Triangle depth sorting and translucent face rendering.
- Experimental hidden line removal.
- Procedural twisted prism generation.
- Custom text-based 3D model format.
- Interactive visualization using Pygame.

## Development environment

The project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

```bash
uv sync
```

## Usage

Run the graphical application:

```bash
uv run wireframe-renderer
```

Alternatively, run the package directly:

```bash
uv run python -m wireframe_renderer
```

The application includes two demonstration models: a cube and a procedurally generated twisted prism.

### Controls

| Key | Action |
|---|---|
| Space | Switch between demonstration models |
| Left / Right | Adjust horizontal camera angle |
| Up / Down | Adjust vertical camera angle |
| W / S | Move the camera closer or farther away |
| F | Toggle triangle rendering |
| H | Toggle experimental hidden line removal |
| Esc | Exit the application |

### Procedural model generation

Generate a twisted prism model:

```bash
uv run python -m wireframe_renderer.procedural.twisted_prism
```

The generated model is saved as `custom.dat` in the current working directory.

The graphical application uses the demonstration models bundled with the package.

### Python interface

The mathematical components can also be used independently of the graphical application:

```python
from wireframe_renderer.geometry import Vector3

a = Vector3(1, 2, 3)
b = Vector3(4, 5, 6)

print((a + b).to_tuple())
print(a.dot(b))
print(a.cross(b).to_tuple())
```

Expected output:

```text
(5, 7, 9)
32
(-3, 6, -3)
```

## Testing

The graphical demonstration can be used for manual verification.
