"""Minimal ModernGL 6 rendering test.

Runs on the desktop with a normal pygame OpenGL window and in the browser
with pygbag/WebGL2. The same rendering code is used on both platforms.

For the web build, pygbag's Python runtime does not bundle ModernGL 6, so the
matching WebAssembly wheel is kept next to this script and installed by
``webgl_bootstrap`` before ``moderngl`` is imported. Build with the same Python
version as the wheel, e.g. ``pygbag --PYBUILD=3.14 renderer_test``.
"""

from __future__ import annotations

import asyncio
import sys

import pygame

import webgl_bootstrap

WIDTH = 1280
HEIGHT = 720

def create_window() -> None:
    """Create a pygame window with an OpenGL context."""
    pygame.display.init()
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)

    if sys.platform == "emscripten":
        # WebGL2 is OpenGL ES 3.0.
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 0)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_ES)
    else:
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_FORWARD_COMPATIBLE_FLAG, 1)

    pygame.init()
    pygame.display.set_caption("ModernGL 6 renderer test")
    pygame.display.set_mode((WIDTH, HEIGHT), flags=pygame.OPENGL | pygame.DOUBLEBUF, vsync=True)


async def main() -> None:
    if sys.platform == "emscripten":
        await webgl_bootstrap.setup(create_window)
    else:
        create_window()

    # Need to defer importing until after ModernGL
    # has been imported by webgl_bootstrap if running in the browser.
    # Otherwise `import moderngl` would happen too early and fail.
    import main_loop
    await main_loop.main()

asyncio.run(main())
