import pygame
import random

pygame.init()
pygame.font.init()

window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Help the shork catch fish!")

background = pygame.image.load("imgs/background.jpeg").convert()
background = pygame.transform.scale(background, (800, 600))
#loads/scales the background image, convert.alpha() not needed bc its not transparent

player = pygame.image.load("imgs/whaleshark.png").convert_alpha()
player = pygame.transform.scale(player, (300, 300))
player_left = player
player_right = pygame.transform.flip(player, True, False)

font = pygame.font.SysFont("arial", 20)
big_font = pygame.font.SysFont("arial", 63)

player_x = 0
player_y = 300
player_vel_x = 0  #vel: how many px the player should move per frame
player_vel_y = 0

falling_object = pygame.image.load("imgs/littlefish.png").convert_alpha()
falling_object = pygame.transform.scale(falling_object, (100, 100))

falling_object_x = 0
falling_object_y = 0
falling_object_vel_x = 0
falling_object_vel_y = 3

collision_count = 0

game_state = 1

def collision_detection():
    return (player_x <= (falling_object_x + falling_object.width) and 
           (player_x + player.width) >= falling_object_x and 
           player_y + 120 <= (falling_object_y + falling_object.height) and 
           (player_y + player.height) >= falling_object_y)


clock = pygame.time.Clock()

while True:
    #take input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit(0)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_vel_x = -6
                player = player_left
            elif event.key == pygame.K_RIGHT:
                player_vel_x = 6
                player = player_right
        if event.type == pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            player_vel_x = 0
    #output
    window.blit(background, (0, 0))

    if game_state == 1:
        player_x += player_vel_x
        player_x = max(0, min(player_x, 800 - player.width))
        player_y += player_vel_y
        window.blit(player, (player_x, player_y)) #draws the player

        falling_object_x += falling_object_vel_x
        falling_object_y += falling_object_vel_y
        window.blit(falling_object, (falling_object_x, falling_object_y)) #draws the falling fish

    if collision_detection():
            collision_count += 1
            falling_object_y = 0
            falling_object_x = random.randint(0, window.width - 100)
            
    window.blit(font.render(f"Fish caught: {collision_count}", True, "white"))


    if falling_object_y >= 600:
        player_x, player_y = 1000, 1000

        falling_object_x, falling_object_y = 1000, 1000
        falling_object_vel_x, falling_object_vel_y = 0, 0

        game_state = 2

    if game_state == 2:
        game_over = big_font.render("You dropped a fish! \nShork is hungry :(", True, "white")
        window.blit(game_over, game_over.get_rect(center=(400, 250)))

    pygame.display.flip()
    clock.tick(60)