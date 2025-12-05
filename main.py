import pygame
import sys
import random

pygame.init()
WIDTH, HEIGHT = 600, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Albero di Natale con Pygame")

# Colori
VERDE = (20, 120, 20)
MARRONE = (120, 70, 15)
GIALLO = (255, 215, 0)
BIANCO = (255, 255, 255)
CELESTE = (100, 160, 255)
NEVE = (245, 245, 245)
COLORI_PALLINE = [(255, 80, 80), (255, 200, 60), (80, 170, 255), (255, 60, 180)]
# Colori dei regali
REGALO1_COLOR = (255, 70, 70)      # rosso
REGALO2_COLOR = (80, 160, 255)     # blu
REGALO3_COLOR = (255, 200, 60)     # giallo
REGALO4_COLOR = (60, 200, 120)     # verde
REGALO5_COLOR = (180, 80, 255)     # viola
REGALO6_COLOR = (200, 40, 40)      # rosso scuro
REGALO_FIOCCO = BIANCO             # colore comune dei fiocchi

# Font per scritta
font = pygame.font.Font(None, 80)
text_surface = font.render("Merry Christmas!", True, BIANCO)

# Funzione per disegnare una stella piena
def draw_star(surface, x, y, size, color):
    points = []
    for i in range(5):
        angle = i * 144
        direction = pygame.math.Vector2(1, 0).rotate(angle)
        px = x + size * direction.x
        py = y + size * direction.y
        points.append((px, py))

    pygame.draw.polygon(surface, color, points, 3) # contorno non riempito

# Neve
snowflakes = [{"x": random.randint(0, WIDTH),
               "y": random.randint(0, HEIGHT),
               "speed": random.uniform(1, 2.5)}
              for _ in range(120)]

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Sfondo
    screen.fill(CELESTE)

    # Neve animata
    for flake in snowflakes:
        pygame.draw.circle(screen, BIANCO, (int(flake["x"]), int(flake["y"])), 3)
        flake["y"] += flake["speed"]
        if flake["y"] > HEIGHT:
            flake["y"] = -5
            flake["x"] = random.randint(0, WIDTH)

    # Testo
    screen.blit(text_surface, (WIDTH//2 - text_surface.get_width()//2, 20))

    # Pavimento innevato
    pygame.draw.rect(screen, NEVE, (0, 550, WIDTH, 100))

    # Tronco
    pygame.draw.rect(screen, MARRONE, (265, 500, 70, 120))

    # Triangoli dell’albero
    pygame.draw.polygon(screen, VERDE, [(300, 140), (240, 260), (360, 260)])
    pygame.draw.polygon(screen, VERDE, [(300, 200), (200, 360), (400, 360)])
    pygame.draw.polygon(screen, VERDE, [(300, 290), (160, 500), (440, 500)])

    # Palline
    palline = [
        (300, 240), (260, 280), (340, 280),
        (230, 370), (370, 370), (300, 330),
        (250, 440), (350, 440), (300, 400)
    ]
    for x, y in palline:
        pygame.draw.circle(screen, random.choice(COLORI_PALLINE), (x, y), 12)

    # Stella
    draw_star(screen, 300, 115, 25, GIALLO)

    # Regali sotto l’albero
    # Regalo 1
    pygame.draw.rect(screen, REGALO1_COLOR, (210, 520, 60, 50))
    pygame.draw.rect(screen, REGALO_FIOCCO, (237, 520, 6, 50))
    pygame.draw.rect(screen, REGALO_FIOCCO, (210, 545, 60, 6))

    # Regalo 2
    pygame.draw.rect(screen, REGALO2_COLOR, (330, 530, 70, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (360, 530, 8, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (330, 552, 70, 6))

    # Regalo 3
    pygame.draw.rect(screen, REGALO3_COLOR, (260, 540, 55, 40))
    pygame.draw.rect(screen, REGALO_FIOCCO, (286, 540, 6, 40))
    pygame.draw.rect(screen, REGALO_FIOCCO, (260, 560, 55, 6))

    # Regalo 4
    pygame.draw.rect(screen, REGALO4_COLOR, (150, 540, 55, 40))
    pygame.draw.rect(screen, REGALO_FIOCCO, (175, 540, 6, 40))
    pygame.draw.rect(screen, REGALO_FIOCCO, (150, 560, 55, 6))

    # Regalo 5
    pygame.draw.rect(screen, REGALO5_COLOR, (400, 545, 65, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (430, 545, 7, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (400, 567, 65, 6))

    # Regalo 6
    pygame.draw.rect(screen, REGALO6_COLOR, (290, 585, 65, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (320, 585, 7, 45))
    pygame.draw.rect(screen, REGALO_FIOCCO, (290, 607, 65, 6))

    pygame.display.flip()

pygame.quit()
sys.exit()
