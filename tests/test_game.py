import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")  # no screen in CI
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")  # no sound card in CI

import pygame
import main as game


def test_both_offscreen_bullets_are_removed():
    yellow = pygame.Rect(100, 300, 55, 40)
    red = pygame.Rect(700, 300, 55, 40)
    bullets = [pygame.Rect(game.WIDTH + 20, 0, 10, 5),
               pygame.Rect(game.WIDTH + 20, 50, 10, 5)]

    game.handle_bullets(bullets, [], yellow, red)

    assert bullets == []