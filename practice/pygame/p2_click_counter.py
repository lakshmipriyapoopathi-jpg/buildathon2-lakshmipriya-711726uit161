import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Click Counter")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 72)

clicks = 0
click_positions = []   # TODO 3: remembers where each click happened

running = True
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # TODO 1: count mouse clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicks += 1
            click_positions.append(event.pos)   # TODO 3: save (x, y) of the click

    # 3. DRAW
    screen.fill((30, 30, 46))

    # TODO 3: draw a circle at every saved click position
    for pos in click_positions:
        pygame.draw.circle(screen, (255, 200, 0), pos, 10)

    # TODO 2: show the count in the middle of the window
    text = font.render(f"Clicks: {clicks}", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()