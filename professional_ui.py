
import pygame
import sys

pygame.init()

# Window settings
WIDTH = 1000
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Virtual Air Canvas - Professional UI")

# Colors
BG = (18, 22, 35)
PANEL = (30, 38, 55)
WHITE = (255, 255, 255)
BLUE = (70, 130, 255)
GREEN = (30, 200, 140)
RED = (240, 75, 85)
YELLOW = (255, 210, 70)

font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 17)

# Drawing colors
palette = [
    (255, 0, 0),
    (255, 255, 0),
    (0, 0, 255),
    (0, 255, 0),
    (255, 255, 255),
    (255, 120, 0),
    (180, 0, 255)
]

selected_color = palette[0]
brush_size = 8


def text(label, x, y, color=WHITE, f=font):
    image = f.render(label, True, color)
    screen.blit(image, (x, y))


def button(label, x, y, width, height, color):
    rect = pygame.Rect(x, y, width, height)

    pygame.draw.rect(screen, color, rect, border_radius=10)

    label_image = small_font.render(label, True, WHITE)

    screen.blit(
        label_image,
        (
            x + (width - label_image.get_width()) // 2,
            y + (height - label_image.get_height()) // 2
        )
    )

    return rect


running = True

while running:

    screen.fill(BG)

    # Header
    pygame.draw.rect(screen, PANEL, (0, 0, WIDTH, 90))

    text("VIRTUAL AIR CANVAS", 30, 25, BLUE)
    text("Professional Drawing Dashboard", 30, 58, WHITE, small_font)

    # Main drawing area
    pygame.draw.rect(
        screen, (245, 245, 245),
        (30, 120, 650, 450),
        border_radius=15
    )

    # Right control panel
    pygame.draw.rect(
        screen, PANEL,
        (710, 120, 260, 450),
        border_radius=15
    )

    text("CONTROL PANEL", 735, 145, BLUE, font)

    # Color palette
    text("Choose Color", 735, 200, WHITE, small_font)

    for i, color in enumerate(palette):
        x = 740 + (i % 4) * 50
        y = 240 + (i // 4) * 55

        pygame.draw.circle(screen, color, (x + 15, y + 15), 15)

        if color == selected_color:
            pygame.draw.circle(
                screen, WHITE, (x + 15, y + 15), 20, 2
            )

    # Brush size
    text(f"Brush Size: {brush_size}", 735, 340, WHITE, small_font)

    smaller = button("-", 735, 375, 65, 40, BLUE)
    bigger = button("+", 815, 375, 65, 40, BLUE)

    # Action buttons
    save_btn = button("SAVE", 735, 440, 90, 45, GREEN)
    undo_btn = button("UNDO", 835, 440, 90, 45, BLUE)

    clear_btn = button("CLEAR", 735, 505, 190, 40, RED)

    text("ESC - Exit", 735, 560, WHITE, small_font)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = event.pos

            for i, color in enumerate(palette):
                x = 740 + (i % 4) * 50
                y = 240 + (i // 4) * 55

                if (mx - (x + 15)) ** 2 + (my - (y + 15)) ** 2 <= 20 ** 2:
                    selected_color = color

            if smaller.collidepoint(mx, my):
                brush_size = max(2, brush_size - 2)

            if bigger.collidepoint(mx, my):
                brush_size = min(40, brush_size + 2)

            if save_btn.collidepoint(mx, my):
                print("Save button selected")

            if undo_btn.collidepoint(mx, my):
                print("Undo button selected")

            if clear_btn.collidepoint(mx, my):
                print("Clear button selected")

    pygame.display.flip()

    pygame.time.Clock().tick(30)


pygame.quit()
sys.exit()

