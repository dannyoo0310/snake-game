import pygame
import random
import math

pygame.init()

# ===== 基本設定 =====
WIDTH = 1100
HEIGHT = 750
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)
title_font = pygame.font.SysFont(None, 70)

# ===== 遊戲狀態 =====
state = "menu"

snake = []
direction = "RIGHT"

food = (0,0)
food_pulse = 0

obstacles = []

move_counter = 0

high_score = 0

game_width = 700
game_height = 500
offset_x = 0
offset_y = 0


# ===== 生成食物 =====
def spawn_food():

    global food

    while True:

        grid_x = random.randrange(0, game_width // BLOCK)
        grid_y = random.randrange(0, game_height // BLOCK)

        x = offset_x + grid_x * BLOCK
        y = offset_y + grid_y * BLOCK

        if (x,y) not in snake and (x,y) not in obstacles:
            food = (x,y)
            return


# ===== 生成障礙物 =====
def spawn_obstacle():

    while True:

        grid_x = random.randrange(0, game_width // BLOCK)
        grid_y = random.randrange(0, game_height // BLOCK)

        x = offset_x + grid_x * BLOCK
        y = offset_y + grid_y * BLOCK

        if (x,y) not in snake and (x,y) != food:
            obstacles.append((x,y))
            return


# ===== 開始遊戲 =====
def start_game(size):

    global snake,direction,obstacles
    global game_width,game_height,offset_x,offset_y,state

    if size=="easy":
        game_width = 900
        game_height = 600

    elif size=="medium":
        game_width = 700
        game_height = 500

    else:
        game_width = 500
        game_height = 350

    offset_x = (WIDTH - game_width)//2
    offset_y = (HEIGHT - game_height)//2

    start_x = offset_x + (game_width//2//BLOCK)*BLOCK
    start_y = offset_y + (game_height//2//BLOCK)*BLOCK

    snake = [(start_x,start_y)]

    direction="RIGHT"

    obstacles.clear()

    spawn_food()

    state="game"


# ===== 主迴圈 =====
running=True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False

        if event.type==pygame.KEYDOWN:

            if event.key==pygame.K_ESCAPE:
                running=False

            if state=="menu":

                if event.key==pygame.K_1:
                    start_game("easy")

                if event.key==pygame.K_2:
                    start_game("medium")

                if event.key==pygame.K_3:
                    start_game("hard")

            elif state=="game":

                if event.key==pygame.K_p:
                    state="pause"

                if event.key==pygame.K_UP and direction!="DOWN":
                    direction="UP"

                elif event.key==pygame.K_DOWN and direction!="UP":
                    direction="DOWN"

                elif event.key==pygame.K_LEFT and direction!="RIGHT":
                    direction="LEFT"

                elif event.key==pygame.K_RIGHT and direction!="LEFT":
                    direction="RIGHT"

            elif state=="pause":

                if event.key==pygame.K_p:
                    state="game"

            elif state=="gameover":

                if event.key==pygame.K_r:
                    state="menu"


    screen.fill((30,30,30))


# ===== MENU =====
    if state=="menu":

        title=title_font.render("SNAKE GAME",True,(255,255,255))
        screen.blit(title,title.get_rect(center=(WIDTH//2,120)))

        start=font.render("Press 1 / 2 / 3 to Start",True,(255,255,0))
        screen.blit(start,start.get_rect(center=(WIDTH//2,260)))

        easy=font.render("1 - Easy",True,(220,220,220))
        medium=font.render("2 - Medium",True,(220,220,220))
        hard=font.render("3 - Hard",True,(220,220,220))

        screen.blit(easy,easy.get_rect(center=(WIDTH//2,330)))
        screen.blit(medium,medium.get_rect(center=(WIDTH//2,370)))
        screen.blit(hard,hard.get_rect(center=(WIDTH//2,410)))

        hs=font.render(f"High Score : {high_score}",True,(255,255,0))
        screen.blit(hs,hs.get_rect(center=(WIDTH//2,470)))

        controls=font.render("Arrow Keys Move  |  P Pause  |  ESC Quit",True,(200,200,200))
        screen.blit(controls,controls.get_rect(center=(WIDTH//2,600)))


# ===== GAME =====
    elif state=="game":

        move_delay=max(6,18-len(snake)//2)

        move_counter+=1

        if move_counter>=move_delay:

            move_counter=0

            head_x,head_y=snake[0]

            if direction=="UP":
                head_y-=BLOCK
            elif direction=="DOWN":
                head_y+=BLOCK
            elif direction=="LEFT":
                head_x-=BLOCK
            elif direction=="RIGHT":
                head_x+=BLOCK

            new_head=(head_x,head_y)

            # 撞牆
            if (head_x<offset_x or head_x>=offset_x+game_width or
                head_y<offset_y or head_y>=offset_y+game_height):
                state="gameover"

            # 撞自己或障礙物
            if new_head in snake or new_head in obstacles:
                state="gameover"

            snake.insert(0,new_head)

            if new_head==food:

                spawn_food()
                spawn_obstacle()

            else:
                snake.pop()


        # 畫邊界
        for x in range(offset_x,offset_x+game_width,BLOCK):
            star=font.render("*",True,(255,255,255))
            screen.blit(star,(x,offset_y))
            screen.blit(star,(x,offset_y+game_height))

        for y in range(offset_y,offset_y+game_height,BLOCK):
            star=font.render("*",True,(255,255,255))
            screen.blit(star,(offset_x,y))
            screen.blit(star,(offset_x+game_width,y))


        # 蘋果動畫
        food_pulse+=1
        size=BLOCK+int(3*abs(math.sin(food_pulse*0.2)))

        pygame.draw.rect(screen,(255,0,0),(food[0],food[1],size,size))


        # 障礙物
        for ox,oy in obstacles:
            pygame.draw.rect(screen,(255,255,255),(ox,oy,BLOCK,BLOCK))


        # 蛇
        for i,(x,y) in enumerate(snake):

            if i==0:
                color=(0,255,0)
            else:
                color=(0,180-i*3,0)

            pygame.draw.rect(screen,color,(x,y,BLOCK,BLOCK))


        score=len(snake)-1

        if score>high_score:
            high_score=score

        score_text=font.render(f"Score : {score}",True,(255,255,255))
        hs_text=font.render(f"High Score : {high_score}",True,(255,255,0))

        screen.blit(score_text,(20,20))
        screen.blit(hs_text,(20,50))


# ===== PAUSE =====
    elif state=="pause":

        pause=title_font.render("PAUSED",True,(255,255,0))
        screen.blit(pause,pause.get_rect(center=(WIDTH//2,350)))

        hint=font.render("Press P to Resume",True,(255,255,255))
        screen.blit(hint,hint.get_rect(center=(WIDTH//2,420)))


# ===== GAME OVER =====
    elif state=="gameover":

        over=title_font.render("GAME OVER",True,(255,60,60))
        screen.blit(over,over.get_rect(center=(WIDTH//2,330)))

        restart=font.render("Press R to Return Menu",True,(255,255,255))
        screen.blit(restart,restart.get_rect(center=(WIDTH//2,400)))


    pygame.display.update()

pygame.quit()