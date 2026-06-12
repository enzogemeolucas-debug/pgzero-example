import pgzrun

WIDTH = 655
HEIGHT = 359

alien = Actor("alien")

background = Actor("background_mountains")
alien.pos = (35, 264)

FPS = 30

def draw():
    background.draw()
    alien.draw()

def update(dt):
    if keyboard.left or keyboard.A:
        alien.x -= 5
    if keyboard.right or keyboard.D:
        alien.x += 5
    if keyboard.up or keyboard.W:
        alien.y -= 5
    if keyboard.down or keyboard.S:
        alien.y += 5

    if alien.x > 700:
        alien.x = -10
    elif alien.x < -10:
        alien.x = 690

def on_mouse_down(pos):
    if alien.collidepoint(pos):
        alien.image = 'alien_hurt'
        sounds.eep.play()
        clock.schedule_unique(make_happy, 1.0)

def make_happy():
    alien.image = 'alien'

pgzrun.go()