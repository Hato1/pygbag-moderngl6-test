# pygbag-moderngl6-test

A Minimal ModernGL 6 rendering test. Switches between two scenes on keypress.

<video src="demo.webm" controls width="100%"></video>


Runs on the desktop with a normal pygame OpenGL window and in the browser
with pygbag/WebGL2. The same rendering code is used on both platforms.

Note:
* ModernGL 6 is still in beta.
* Pygbag doesn't officially support ModernGL so importing it the first time is hacky. Subsequent imports can be normal as can be seen in main_loop.py
* At time of writing, the only emscripten wheels for ModernGL 6 target Python3.14. Pygbag 0.9.3 added support for Python3.14 so that's okay.


# How to run
This project is managed with [UV](https://docs.astral.sh/uv/getting-started/installation/) which will prepare the pinned python version and dependencies automatically for you.
```zsh
# Desktop
uv run python src/main.py

# Web
uv run python -m pygbag --PYBUILD=3.14 src/main.py
```