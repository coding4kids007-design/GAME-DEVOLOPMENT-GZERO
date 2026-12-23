
import pgzrun
import random

# Screen dimensions
WIDTH = 1200
HEIGHT = 600

# Defining colours
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Create a ship
ship = Actor('galaga')
bug = Actor('bug')

ship.pos = (WIDTH // 2, HEIGHT - 60)

speed = 5

# Define a list for bullets
bullets = []

# Define a list of enemies
enemies = []

enemies.append(Actor('bug'))

# Now the enemies will be in a straight line
enemies[-1].x = 10

# Starting off the screen
enemies[-1].y = -100

# Slowly the enemy will come down


def update():
    global score

    # Move the ship left or right with arrow keys
    if keyboard.left:
        ship.x -= speed
        if ship.x <= 0:
            ship.x = 0

    elif keyboard.right:
        ship.x += speed
        if ship.x >= WIDTH:
            ship.x = WIDTH

    # Bullets are fired using the space key
    # Firing should happen only once per key press
    # So we use on_key_down() instead of keyboard.space

    # Move bullets upwards
    for bullet in bullets:
        # If the bullet reaches the top of the screen,
        # remove it from the list
        if bullet.y <= 0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10

    # Move enemies downwards
    for enemy in enemies:
        enemy.y += 5

        # If the bug touches the bottom,
        # make it go back up
        if enemy.y >= HEIGHT:
            enemy.y = -100
            enemy.x = random.randint(50, WIDTH - 50)

        # Check if the enemy hits a bullet
        for bullet in bullets:
            if enemy.colliderect(bullet):
                score += 100

                # Destroy the bullet
                bullets.remove(bullet)

                # Destroy the bug
                enemies.remove(enemy)


# Score
score = 0

# Display the score
def displayScore():
    screen.draw.text(str(score), (50, 30))


# Fire a bullet when the space key is pressed
def on_key_down(key):
    if key == keys.SPACE:
        bullets.append(Actor('bullet'))

        # Set the last bullet's position
        bullets[-1].x = ship.x
        bullets[-1].y = ship.y - 50


# Draw everything on the screen
def draw():
    screen.clear()
    screen.fill(BLUE)

    # Draw bullets
    for bullet in bullets:
        bullet.draw()

    # Draw enemies
    for enemy in enemies:
        enemy.draw()

    # Draw the ship last
    ship.draw()

    displayScore()


pgzrun.go()
