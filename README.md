# pygbag-moderngl6-test

A Minimal ModernGL 6 rendering test.

Runs on the desktop with a normal pygame OpenGL window and in the browser
with pygbag/WebGL2. The same rendering code is used on both platforms.

Pygbag doesn't officially support ModernGL, so a importing it the first time is hacky and requires a ModernGL wheel built for Emscripten. Subsequent imports can be normal as can be seen in main_loop.py

At time of writing Pygbag supports up to Python3.14, and the emscripten wheels for ModernGL 6 only targets Python3.14.
https://pypi.org/project/moderngl/#history

# How to run
This project is manageed with [UV](https://docs.astral.sh/uv/getting-started/installation/).

UV will prepare the pinned python version and dependencies automatically for you.
```zsh
# Desktop
uv run python src/main.py

# Web
uv run python -m pygbag --PYBUILD=3.14 src/main.py
```