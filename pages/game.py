import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame
import streamlit as st

import random

pygame.init()
surface = pygame.Surface((400, 300))
surface.fill((30, 30, 60))
pygame.draw.circle(surface, (255, 200, 0), (200, 150), 50)

# Convert the Pygame surface into an image Streamlit can display
pygame.image.save(surface, "frame.png")
st.image("frame.png")


# 1. Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 640, 520
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Factor Catcher - Class 5 Maths")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 26, bold=True)
small_font = pygame.font.SysFont("arial", 20)

# Colors
WHITE = (255, 255, 255)
BG_COLOR = (25, 32, 48)
PLAYER_COLOR = (70, 190, 120)
ORB_COLOR = (240, 190, 60)
TEXT_COLOR = (240, 240, 240)
GOOD_COLOR = (90, 230, 130)
BAD_COLOR = (240, 90, 90)

# 2. Game State
TARGETS = [12, 16, 18, 20, 24, 30]
target_num = random.choice(TARGETS)
score = 0
lives = 3
feedback_text = "Catch factors of the target! Dodge non-factors."
feedback_color = TEXT_COLOR

# Player basket
player = pygame.Rect(WIDTH // 2 - 55, HEIGHT - 55, 110, 22)
player_speed = 7

# Falling number orb
def spawn_orb(target):
  # 50% chance to spawn a true factor, 50% chance for a non-factor
  factors = [d for d in range(1, target + 1) if target % d == 0]
  non_factors = [d for d in range(2, target) if target % d != 0]

  if random.random() < 0.5 or not non_factors:
    val = random.choice(factors)
  else:
    val = random.choice(non_factors)

  x = random.randint(40, WIDTH - 40)
  return {"x": x, "y": -25, "radius": 24, "val": val, "speed": 4}

orb = spawn_orb(target_num)

# 3. Main Game Loop
running = True
while running:
  clock.tick(60)

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN and lives <= 0 and event.key == pygame.K_r:
      # Restart game on 'R'
      score = 0
      lives = 3
      target_num = random.choice(TARGETS)
      orb = spawn_orb(target_num)
      feedback_text = "New game! Catch the factors."
      feedback_color = TEXT_COLOR

  if lives > 0:
    # Move player with Left / Right arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 10:
      player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH - 10:
      player.x += player_speed

    # Move falling number
    orb["y"] += orb["speed"]
    orb_rect = pygame.Rect(
        orb["x"] - orb["radius"],
        orb["y"] - orb["radius"],
        orb["radius"] * 2,
        orb["radius"] * 2,
    )

    # Check collision with player basket
    if player.colliderect(orb_rect):
      val = orb["val"]
      q, r = divmod(target_num, val)
      if r == 0:
        score += 10
        feedback_text = f"Great! {target_num} ÷ {val} = {q} (remainder 0 → Factor!)"
        feedback_color = GOOD_COLOR
        # Pick a new target every 30 points
        if score % 30 == 0:
          target_num = random.choice(TARGETS)
      else:
        lives -= 1
        feedback_text = f"Oops! {target_num} ÷ {val} = {q} rem {r} (Not a factor)"
        feedback_color = BAD_COLOR

      orb = spawn_orb(target_num)

    # Respawn if missed off bottom of screen
    elif orb["y"] - orb["radius"] > HEIGHT:
      orb = spawn_orb(target_num)

  # 4. Draw Everything
  screen.fill(BG_COLOR)

  # Header info
  target_surf = font.render(f"Target Number: {target_num}", True, WHITE)
  stats_surf = small_font.render(f"Score: {score}   |   Lives: {lives}", True, WHITE)
  fb_surf = small_font.render(feedback_text, True, feedback_color)

  screen.blit(target_surf, (20, 15))
  screen.blit(stats_surf, (WIDTH - 220, 20))
  screen.blit(fb_surf, (20, 55))

  if lives > 0:
    # Draw basket
    pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)

    # Draw falling number circle
    pygame.draw.circle(screen, ORB_COLOR, (orb["x"], int(orb["y"])), orb["radius"])
    num_surf = font.render(str(orb["val"]), True, BG_COLOR)
    num_rect = num_surf.get_rect(center=(orb["x"], int(orb["y"])))
    screen.blit(num_surf, num_rect)
  else:
    over_surf = font.render(f"Game Over! Final Score: {score}", True, BAD_COLOR)
    retry_surf = small_font.render("Press R to play again", True, WHITE)
    screen.blit(over_surf, over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
    screen.blit(retry_surf, retry_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))

  pygame.display.flip()

pygame.quit()
