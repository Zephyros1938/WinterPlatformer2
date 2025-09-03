import OpenGL.GL as GL
import glfw as GLFW
from pyglm.glm import vec2
from resources.scripts.window import Window, WindowHints
import resources.scripts.constants.keys as KEYS
import resources.scripts.physics.collision as collision


class GameWindow(Window):
    def __init__(self, resolution: tuple[int, int] = (800, 600)):
        hints: WindowHints = WindowHints.default()
        hints.viewport = resolution
        hints.debugWindowCreation = True
        super().__init__(hints)
    def render(self):
        pass
    def on_key(self, key, scancode, action, mods):
        if (key == KEYS.ESCAPE and action == GLFW.PRESS and not self.G_KEYSTATES[key] and GLFW.MOD_SHIFT == mods):
            self.set_should_close(True)
        if (action == GLFW.PRESS and not self.G_KEYSTATES[key]):
            print(f"Key Pressed: {key}")
    def update(self, delta: float):
        pass

def main()->int:
    # w = GameWindow()
    # w.run()
    w = collision.BoxCollider2D([
        -5.0,  2.0,   # far left
        -3.2, -4.5,   # bottom-left
         0.0, -6.0,   # bottom-center
         4.1, -3.3,   # bottom-right
         6.5, -1.0,   # far right lower
         7.0,  2.5,   # far right upper
         5.0,  6.2,   # top-right
         1.5,  7.5,   # very top
        -2.0,  6.8,   # top-left
        -4.8,  4.0,   # left-upper
        -6.2,  0.5,   # farthest left
        -5.5, -2.5    # left-bottom
    ], vec2(0,0), 0);
    return 0

if __name__ == "__main__":
    exitCode = main()
    print(f"Main exited with code {exitCode}")
