import pygame
import math
import random

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 700, 500
PLAYER_START_X = 370
PLAYER_START_Y = 70
ENEMY_POSITION_Y_MIN = 50
ENEMY_POSITION_Y_MAX = 150
ENEMY_SPEED_X = 10
ENEMY_SPEED_Y = 40
PLAYER_SPEED = 5
BULLET_SPEED = 10
COLLISION_DISTANCE = 27

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Space invader')


playerImg = pygame.image.load('player.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemys = 6

for i in range(num_of_enemys):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyY.append(random.randint(ENEMY_POSITION_Y_MAX, ENEMY_POSITION_Y_MIN))
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

bullet = pygame.image.load('bullet.png')
bulletX = 0
bulletY = playerY
bulletY_change = BULLET_SPEED
bullet_state = 'ready'

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 36)
textX = 10
textY = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = font.render('Score: ' + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))
def game_over(x, y):
    over_text = over_font.render('GAME OVER!', True, (255, 255, 255))
    screen.blit(over_text, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))
def fire_bullet(x, y):
    global bullet_state
    bullet_state = 'fire'
    screen.blit(bullet, (x + 16, y + 10))
def is_collision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX, 2) + (enemyY - bulletY, 2))
    return distance < COLLISION_DISTANCE