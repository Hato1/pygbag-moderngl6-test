import asyncio

import moderngl
import pygame

from pipelines import triangle_example, water_example


async def main() -> None:
    ctx = moderngl.get_context()
    print(f"ModernGL {moderngl.__version__}: {ctx.info['renderer']} ({ctx.info['version']})")

    ctx.screen.size = pygame.display.get_window_size()
    ctx.screen.clear_color = (0.05, 0.05, 0.05, 1.0)
    pipelines = [
        triangle_example.create_pipeline(ctx),
        water_example.create_pipeline(ctx)
    ]
    pipeline = pipelines[0]

    clock = pygame.time.Clock()
    start = pygame.time.get_ticks()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                pipeline = pipelines[1] if pipeline == pipelines[0] else pipelines[0]

        pipeline["time"] = (pygame.time.get_ticks() - start) / 1000.0

        ctx.start_frame()
        ctx.screen.clear()
        pipeline.run()
        ctx.end_frame()

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()
