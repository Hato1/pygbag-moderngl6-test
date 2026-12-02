"""Draws a rotating triangle"""

import moderngl

VERTEX_SHADER = """
    #version 330 core

    uniform float time;

    vec2 vertices[3] = vec2[](
        vec2(0.0, 0.8),
        vec2(-0.866, -0.7),
        vec2(0.866, -0.7)
    );

    void main() {
        float c = cos(time);
        float s = sin(time);
        mat2 rotation = mat2(c, s, -s, c);
        gl_Position = vec4(rotation * vertices[gl_VertexID], 0.0, 1.0);
    }
"""

FRAGMENT_SHADER = """
    #version 330 core

    layout (location = 0) out vec4 out_color;

    void main() {
        out_color = vec4(1.0, 0.5, 0.0, 1.0);
    }
"""


def create_pipeline(ctx: moderngl.Context) -> moderngl.Pipeline:
    """Create the rotating triangle pipeline."""
    ctx.shaders["triangle.vert"] = VERTEX_SHADER
    ctx.shaders["triangle.frag"] = FRAGMENT_SHADER
    return ctx.pipeline(
        "triangle.vert",
        "triangle.frag",
        uniforms={"time": "float"},
        vertex_array=ctx.empty_vertex_array,
        vertices=3,
        framebuffer=ctx.screen,
    )
