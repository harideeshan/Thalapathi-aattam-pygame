import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Majaa Game by hari deeshan")

clock = pygame.time.Clock()

# PLAYER
player_x = 100
player_y = 100
player_size = 60
player_speed = 5

player_img = pygame.image.load("face.png")
player_img = pygame.transform.scale(player_img, (player_size, player_size))

# ENEMIES
enemies = []

for i in range(5):
    enemy = {
        "x": random.randint(WIDTH, WIDTH + 500),
        "y": random.randint(0, HEIGHT - 50),
        "size": 50,
        "speed": random.randint(3, 7)
    }
    enemies.append(enemy)

# SCORE
score = 0
font = pygame.font.SysFont("Arial", 30)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed

    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed

    if keys[pygame.K_DOWN] and player_y < HEIGHT - player_size:
        player_y += player_speed

    # PLAYER RECT
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)

    # ENEMY MOVEMENT + COLLISION
    for enemy in enemies:
        enemy["x"] -= enemy["speed"]

        if enemy["x"] < -enemy["size"]:
            enemy["x"] = random.randint(WIDTH, WIDTH + 300)
            enemy["y"] = random.randint(0, HEIGHT - enemy["size"])
            enemy["speed"] = random.randint(3, 8)
            score += 1

        enemy_rect = pygame.Rect(
            enemy["x"],
            enemy["y"],
            enemy["size"],
            enemy["size"]
        )

        if player_rect.colliderect(enemy_rect):
            print("GAME OVER")
            running = False

    screen.fill((15, 15, 25))

    # DRAW PLAYER
    screen.blit(player_img, (player_x, player_y))

    # DRAW ALL ENEMIES
    for enemy in enemies:
        pygame.draw.rect(
            screen,
            (255, 70, 70),
            (enemy["x"], enemy["y"], enemy["size"], enemy["size"])
        )

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (20, 20))

    pygame.display.update()
    clock.tick(60)

pygame.quit()