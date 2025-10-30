import pygame
import sys

pygame.init()

ANCHO, ALTO = 800, 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Cuidá el Monóxido de Carbono")

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (200, 50, 50)
AZUL = (50, 100, 200)
GRIS = (200, 200, 200)
VERDE = (50, 200, 100)
MARRON = (139, 69, 19)
AMARILLO = (255, 220, 0)

fuente = pygame.font.SysFont("arial", 26)
fuente_grande = pygame.font.SysFont("arial", 48, True)

jugador = pygame.Rect(180, 150, 35, 35)
velocidad = 5

nivel_CO = 0
CO_subida = 0.02
puntos = 0

habitaciones = {
    "cocina": pygame.Rect(50, 50, 300, 220),
    "living": pygame.Rect(450, 50, 300, 220),
    "dormitorio": pygame.Rect(50, 330, 300, 220),
    "baño": pygame.Rect(450, 330, 300, 220),
}

puertas = {
    "cocina_living": pygame.Rect(350, 140, 40, 60),
    "cocina_dormitorio": pygame.Rect(190, 270, 60, 40),
    "living_baño": pygame.Rect(590, 270, 60, 40),
    "dormitorio_baño": pygame.Rect(350, 430, 40, 60),
}
puertas_abiertas = {p: False for p in puertas}

ventanas = {
    "cocina": pygame.Rect(120, 100, 60, 40),
    "living": pygame.Rect(650, 100, 60, 40),
    "dormitorio": pygame.Rect(120, 450, 60, 40),
    "baño": pygame.Rect(650, 450, 60, 40),
}
ventanas_abiertas = {v: False for v in ventanas}
tareas_completadas = {v: False for v in ventanas}

estufas = [
    pygame.Rect(270, 200, 40, 40),
    pygame.Rect(520, 400, 40, 40)
]

clock = pygame.time.Clock()

def mover_jugador(dx, dy):
    jugador.x += dx
    jugador.y += dy

def pantalla_inicio():
    esperando = True
    while esperando:
        VENTANA.fill(GRIS)
        titulo = fuente_grande.render("Cuidá el Monóxido de Carbono", True, NEGRO)
        texto1 = fuente.render("Instrucciones:", True, NEGRO)
        texto2 = fuente.render("Usá las flechas para moverte.", True, NEGRO)
        texto3 = fuente.render("Apretá ESPACIO para abrir puertas o ventanas.", True, NEGRO)
        texto4 = fuente.render("Abrí todas las ventanas para ganar puntos y salvar la casa.", True, NEGRO)
        texto5 = fuente.render("Si el nivel de CO llega al 100%, perdés.", True, ROJO)
        texto6 = fuente.render("Presioná ESPACIO para comenzar.", True, VERDE)

        VENTANA.blit(titulo, (ANCHO // 2 - titulo.get_width() // 2, 120))
        VENTANA.blit(texto1, (150, 220))
        VENTANA.blit(texto2, (150, 260))
        VENTANA.blit(texto3, (150, 300))
        VENTANA.blit(texto4, (150, 340))
        VENTANA.blit(texto5, (150, 380))
        VENTANA.blit(texto6, (ANCHO // 2 - texto6.get_width() // 2, 460))

        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                esperando = False

def pantalla_victoria():
    VENTANA.fill(NEGRO)
    texto1 = fuente_grande.render("¡Felicidades!", True, VERDE)
    texto2 = fuente_grande.render("Salvaste la Tierra", True, AMARILLO)
    VENTANA.blit(texto1, (ANCHO // 2 - texto1.get_width() // 2, ALTO // 2 - 60))
    VENTANA.blit(texto2, (ANCHO // 2 - texto2.get_width() // 2, ALTO // 2 + 10))
    pygame.display.flip()
    pygame.time.wait(5000)

pantalla_inicio()

jugando = True
while jugando:
    clock.tick(60)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        mover_jugador(-velocidad, 0)
    if teclas[pygame.K_RIGHT]:
        mover_jugador(velocidad, 0)
    if teclas[pygame.K_UP]:
        mover_jugador(0, -velocidad)
    if teclas[pygame.K_DOWN]:
        mover_jugador(0, velocidad)

    for nombre, puerta in puertas.items():
        if jugador.colliderect(puerta) and teclas[pygame.K_SPACE]:
            puertas_abiertas[nombre] = not puertas_abiertas[nombre]
            pygame.time.wait(200)

    for nombre, ventana in ventanas.items():
        if jugador.colliderect(ventana) and teclas[pygame.K_SPACE]:
            if not tareas_completadas[nombre]:
                ventanas_abiertas[nombre] = True
                tareas_completadas[nombre] = True
                puntos += 100
                pygame.time.wait(200)
                break

    nivel_CO += CO_subida
    for estufa in estufas:
        if jugador.colliderect(estufa.inflate(100, 100)):
            nivel_CO += 0.1
    if any(ventanas_abiertas.values()):
        nivel_CO -= 0.3
    nivel_CO = max(0, min(100, nivel_CO))

    if nivel_CO >= 100:
        texto = fuente.render("¡Te intoxicás con CO!", True, ROJO)
        VENTANA.blit(texto, (ANCHO // 2 - 200, ALTO // 2))
        pygame.display.flip()
        pygame.time.wait(3000)
        break

    if all(tareas_completadas.values()):
        pantalla_victoria()
        break

    VENTANA.fill(GRIS)
    for habitacion in habitaciones.values():
        pygame.draw.rect(VENTANA, BLANCO, habitacion)
        pygame.draw.rect(VENTANA, MARRON, habitacion, 4)
    for nombre, puerta in puertas.items():
        color = VERDE if puertas_abiertas[nombre] else NEGRO
        pygame.draw.rect(VENTANA, color, puerta)
    for estufa in estufas:
        pygame.draw.rect(VENTANA, ROJO, estufa)
        pygame.draw.rect(VENTANA, NEGRO, estufa, 2)
    for nombre, ventana in ventanas.items():
        color = VERDE if ventanas_abiertas[nombre] else AZUL
        pygame.draw.rect(VENTANA, color, ventana)
        pygame.draw.rect(VENTANA, NEGRO, ventana, 2)
    pygame.draw.rect(VENTANA, AMARILLO, jugador)

    pygame.draw.rect(VENTANA, NEGRO, (50, 550, 700, 20))
    pygame.draw.rect(VENTANA, ROJO, (50, 550, 7 * nivel_CO, 20))
    texto_CO = fuente.render(f"Nivel de CO: {int(nivel_CO)}%", True, NEGRO)
    texto_puntos = fuente.render(f"Puntos: {puntos}", True, NEGRO)
    tareas_restantes = sum(1 for t in tareas_completadas.values() if not t)
    texto_tareas = fuente.render(f"Tareas restantes: {tareas_restantes}", True, NEGRO)
    VENTANA.blit(texto_CO, (50, 510))
    VENTANA.blit(texto_puntos, (ANCHO // 2 - 50, 510))
    VENTANA.blit(texto_tareas, (ANCHO - 300, 510))

    pygame.mixer.music.load("./musica.mp3")
    pygame.mixer.music.play(-1)

    pygame.display.flip()

pygame.quit()
sys.exit()
