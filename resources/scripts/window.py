import glfw as GLFW
import OpenGL.GL as GL

##
##      Window Base
##

# Window Flags
def default_window_flags() -> dict[int, int]:
    return {
        GLFW.CONTEXT_VERSION_MAJOR: 4,
        GLFW.CONTEXT_VERSION_MINOR: 6,
        GLFW.OPENGL_PROFILE: GLFW.OPENGL_CORE_PROFILE,
        GLFW.OPENGL_FORWARD_COMPAT: GLFW.TRUE,
        GLFW.VISIBLE: GLFW.FALSE,
    }

# Window Base
class WindowBase:
    def __init__(self, viewport: tuple[int,int], name = "glfw window", flags:dict[int,int] = default_window_flags(), debug:bool = False):
        if not GLFW.init():
            raise Exception("Failed to initialize GLFW!")
        for (hint, value) in flags.items():
            GLFW.window_hint(hint, value)
        window = GLFW.create_window(viewport[0], viewport[1], name, None, None);
        if not window:
            GLFW.terminate()
            raise Exception("Failed to create GLFW window!")
        GLFW.make_context_current(window)
        self.handle = window
        if debug:
            from OpenGL.GL import glGetString, GL_VERSION
            GLFW.set_error_callback(lambda error, desc: print(f"GLFW ERROR {error}: {desc.decode()}"))
            print(f"OpenGL Version: {glGetString(GL_VERSION)}")
    def destroy(self):
        GLFW.destroy_window(self.handle)
        GLFW.terminate()
    def poll_events(self):
        GLFW.poll_events()
    def swap_buffers(self):
        GLFW.swap_buffers(self.handle)
    def get_should_close(self)->bool:
        return GLFW.window_should_close(self.handle)
    def set_should_close(self, should_close: bool):
        GLFW.set_window_should_close(self.handle, should_close)
    def get_key(self, key):
        return GLFW.get_key(self.handle, key)
    def get_mouse_button(self,button):
        return GLFW.get_mouse_button(self.handle, button)
    def get_cursor_pos(self)->tuple[float,float]:
        return GLFW.get_cursor_pos(self.handle)
    def set_cursor_pos(self, pos:tuple[float,float]):
        GLFW.set_cursor_pos(self.handle, pos[0], pos[1])
    def get_cursor_mode(self):
        return GLFW.get_input_mode(self.handle, GLFW.CURSOR)
    def set_cursor_mode(self, mode:int):
        GLFW.set_input_mode(self.handle, GLFW.CURSOR, mode)
    def set_window_size(self, size:tuple[int,int]):
        GLFW.set_window_size(self.handle, size[0], size[1])
    def get_window_size(self) -> tuple[int,int]:
        return GLFW.get_window_size(self.handle)
    def show(self):
        GLFW.show_window(self.handle)
    def hide(self):
        GLFW.hide_window(self.handle)
    def set_visibility(self, visibility:bool):
         self.show() if visibility else self.hide()

##
##      Window
##

from resources.scripts.physics.time import Time

class WindowHints:
    def __init__(self, name:str, flags: dict[int, int]=default_window_flags(),debugWindowCreation:bool=False,viewport:tuple[int,int]=(800,600)):
        self.name = name
        self.flags = flags
        self.debugWindowCreation = debugWindowCreation
        self.viewport = viewport

    @staticmethod
    def default():
        return WindowHints("GLFW Window")

class Window(WindowBase):
    baseWindow: WindowBase
    G_KEYSTATES: list[bool] = [False for i in range (349)]
    def __init__(self, hints:WindowHints = WindowHints.default()):
        super().__init__(hints.viewport, hints.name, hints.flags, hints.debugWindowCreation)
        self._hints = hints
        self._time = Time(GLFW.get_time)

    def __update(self):
        self.update(self._time.tick().delta);

    def update(self, delta: float):
        pass

    def run(self):
        self.on_init()
        self.show()
        while not self.get_should_close():
            self.poll_events()
            self.__update()
            self.render()
            self.swap_buffers()
        self.destroy()

    def on_init(self):
        GLFW.set_window_user_pointer(self.handle, self)
        GLFW.set_key_callback(self.handle, self._key_callback)
        GLFW.set_cursor_pos_callback(self.handle, self._cursor_callback)
        GLFW.set_scroll_callback(self.handle, self._scroll_callback)
        GLFW.set_framebuffer_size_callback(self.handle, self._resize_callback)
        self.set_window_size(self._hints.viewport)
        GL.glClearColor(0.0, 0.0, 0.0, 0.0)

    def render(self):
        raise NotImplementedError()

    def _key_callback(self, window, key, scancode, action, mods):
        self = GLFW.get_window_user_pointer(window)
        if hasattr(self, "on_key"):
            self.on_key(key, scancode, action, mods)
        if (action == GLFW.PRESS):
            self.G_KEYSTATES[key] = True
        if (action == GLFW.RELEASE):
            self.G_KEYSTATES[key] = False

    def _cursor_callback(self, window, xpos, ypos):
        self = GLFW.get_window_user_pointer(window)
        if hasattr(self, "on_mouse_move"):
            self.on_mouse_move(xpos, ypos)

    def _scroll_callback(self, window, xoffset, yoffset):
        self = GLFW.get_window_user_pointer(window)
        if hasattr(self, "on_scroll"):
            self.on_scroll(xoffset, yoffset)

    def _resize_callback(self, window, width, height):
        self = GLFW.get_window_user_pointer(window)
        if hasattr(self, "on_resize"):
            self.on_resize(width, height)
