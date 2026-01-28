import tkinter as tk
from tkinter import ttk, messagebox
import pygame
import sys
import random
import time
from pygame.locals import *

# 初始化pygame
pygame.init()
# 全局常量
WIDTH, HEIGHT = 400, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# ===================== 游戏1：贪吃蛇 =====================
def snake_game():
    # 游戏初始化
    screen = pygame.display.set_mode((400, 400))
    pygame.display.set_caption("🐍 贪吃蛇")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("微软雅黑", 20)

    # 蛇的初始设置
    snake = [(200, 200), (190, 200), (180, 200)]
    snake_dir = (10, 0)
    food = (random.randint(0, 39)*10, random.randint(0, 39)*10)
    score = 0

    def show_score():
        score_text = font.render(f"得分: {score}", True, YELLOW)
        screen.blit(score_text, (10, 10))

    running = True
    game_over = False
    while running:
        while game_over:
            screen.fill(BLACK)
            over_text = font.render(f"游戏结束！得分: {score}", True, RED)
            restart_text = font.render("按R重新开始 | 按Q退出", True, WHITE)
            screen.blit(over_text, (100, 150))
            screen.blit(restart_text, (80, 200))
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                    game_over = False
                if event.type == KEYDOWN:
                    if event.key == K_q:
                        running = False
                        game_over = False
                    if event.key == K_r:
                        snake_game()  # 重新开始

        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN:
                if event.key == K_UP and snake_dir != (0, 10):
                    snake_dir = (0, -10)
                elif event.key == K_DOWN and snake_dir != (0, -10):
                    snake_dir = (0, 10)
                elif event.key == K_LEFT and snake_dir != (10, 0):
                    snake_dir = (-10, 0)
                elif event.key == K_RIGHT and snake_dir != (-10, 0):
                    snake_dir = (10, 0)

        # 移动蛇头
        head_x, head_y = snake[0]
        new_head = (head_x + snake_dir[0], head_y + snake_dir[1])
        snake.insert(0, new_head)

        # 撞墙/撞自己判定
        if (new_head[0] < 0 or new_head[0] >= 400 or
            new_head[1] < 0 or new_head[1] >= 400 or
            new_head in snake[1:]):
            game_over = True

        # 吃食物判定
        if new_head == food:
            score += 10
            food = (random.randint(0, 39)*10, random.randint(0, 39)*10)
        else:
            snake.pop()

        # 绘制画面
        screen.fill(BLACK)
        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], 10, 10))
        pygame.draw.rect(screen, RED, (food[0], food[1], 10, 10))
        show_score()
        pygame.display.update()
        clock.tick(15)

    pygame.quit()

# ===================== 游戏2：飞机大战 =====================
def plane_game():
    # 游戏初始化
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("✈️ 飞机大战")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("微软雅黑", 20)

    # 玩家飞机
    player_img = pygame.Surface((40, 60))
    player_img.fill(BLUE)
    player_rect = player_img.get_rect(center=(WIDTH//2, HEIGHT-80))
    player_speed = 8

    # 子弹设置
    bullet_img = pygame.Surface((5, 15))
    bullet_img.fill(YELLOW)
    bullets = []
    bullet_speed = 12

    # 敌机设置
    enemy_img = pygame.Surface((40, 40))
    enemy_img.fill(RED)
    enemies = []
    enemy_speed = 5
    enemy_spawn_time = 0

    score = 0

    def show_score():
        score_text = font.render(f"得分: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

    running = True
    while running:
        screen.fill(BLACK)
        current_time = pygame.time.get_ticks()

        # 事件处理
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN:
                if event.key == K_SPACE:  # 发射子弹
                    bullet_rect = bullet_img.get_rect(center=player_rect.center)
                    bullets.append(bullet_rect)

        # 玩家移动
        keys = pygame.key.get_pressed()
        if keys[K_LEFT] and player_rect.left > 0:
            player_rect.x -= player_speed
        if keys[K_RIGHT] and player_rect.right < WIDTH:
            player_rect.x += player_speed
        if keys[K_UP] and player_rect.top > 0:
            player_rect.y -= player_speed
        if keys[K_DOWN] and player_rect.bottom < HEIGHT:
            player_rect.y += player_speed

        # 生成敌机
        if current_time - enemy_spawn_time > 800:
            enemy_rect = enemy_img.get_rect(x=random.randint(0, WIDTH-40), y=-40)
            enemies.append(enemy_rect)
            enemy_spawn_time = current_time

        # 子弹移动
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # 敌机移动
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.top > HEIGHT:
                enemies.remove(enemy)
            # 碰撞检测（子弹打敌机）
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 10

        # 绘制元素
        screen.blit(player_img, player_rect)
        for bullet in bullets:
            screen.blit(bullet_img, bullet)
        for enemy in enemies:
            screen.blit(enemy_img, enemy)
        show_score()

        pygame.display.update()
        clock.tick(60)

    pygame.quit()

# ===================== 游戏3：俄罗斯方块 =====================
def tetris_game():
    # 方块形状和颜色
    SHAPES = [
        [[1, 1, 1, 1]],  # I
        [[1, 1], [1, 1]],  # O
        [[1, 1, 1], [0, 1, 0]],  # T
        [[1, 1, 1], [1, 0, 0]],  # L
        [[1, 1, 1], [0, 0, 1]],  # J
        [[1, 1, 0], [0, 1, 1]],  # S
        [[0, 1, 1], [1, 1, 0]]   # Z
    ]
    COLORS = [CYAN, YELLOW, PURPLE, ORANGE, BLUE, GREEN, RED]
    BLOCK_SIZE = 30
    GRID_WIDTH, GRID_HEIGHT = 10, 20
    WIN_WIDTH = GRID_WIDTH * BLOCK_SIZE
    WIN_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

    # 游戏初始化
    screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
    pygame.display.set_caption("🧱 俄罗斯方块")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("微软雅黑", 20)

    # 初始化游戏网格
    grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

    # 随机生成方块
    def new_piece():
        shape = random.choice(SHAPES)
        color = COLORS[SHAPES.index(shape)]
        x = GRID_WIDTH // 2 - len(shape[0]) // 2
        y = 0
        return shape, color, x, y

    shape, color, x, y = new_piece()
    score = 0
    fall_time = 0
    fall_speed = 0.5

    def draw_grid():
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                pygame.draw.rect(screen, grid[row][col],
                                (col*BLOCK_SIZE, row*BLOCK_SIZE, BLOCK_SIZE-1, BLOCK_SIZE-1))

    def draw_piece():
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(screen, color,
                                    ((x+j)*BLOCK_SIZE, (y+i)*BLOCK_SIZE, BLOCK_SIZE-1, BLOCK_SIZE-1))

    def check_collision(new_x, new_y, new_shape):
        for i, row in enumerate(new_shape):
            for j, cell in enumerate(row):
                if cell:
                    cx = new_x + j
                    cy = new_y + i
                    if cx < 0 or cx >= GRID_WIDTH or cy >= GRID_HEIGHT:
                        return True
                    if cy >= 0 and grid[cy][cx] != BLACK:
                        return True
        return False

    def clear_lines():
        nonlocal score, grid
        lines_cleared = 0
        new_grid = []
        for row in grid:
            if BLACK not in row:
                lines_cleared += 1
            else:
                new_grid.append(row)
        # 补全行
        for _ in range(lines_cleared):
            new_grid.insert(0, [BLACK for _ in range(GRID_WIDTH)])
        grid = new_grid
        score += lines_cleared * 100

    running = True
    while running:
        screen.fill(BLACK)
        current_time = pygame.time.get_ticks() / 1000

        # 事件处理
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN:
                if event.key == K_LEFT:
                    if not check_collision(x-1, y, shape):
                        x -= 1
                if event.key == K_RIGHT:
                    if not check_collision(x+1, y, shape):
                        x += 1
                if event.key == K_DOWN:
                    if not check_collision(x, y+1, shape):
                        y += 1
                if event.key == K_UP:  # 旋转
                    rotated = list(zip(*shape[::-1]))
                    if not check_collision(x, y, rotated):
                        shape = rotated

        # 自动下落
        if current_time - fall_time > fall_speed:
            if not check_collision(x, y+1, shape):
                y += 1
            else:
                # 固定方块到网格
                for i, row in enumerate(shape):
                    for j, cell in enumerate(row):
                        if cell:
                            grid[y+i][x+j] = color
                clear_lines()
                # 生成新方块
                shape, color, x, y = new_piece()
                # 游戏结束判定
                if check_collision(x, y, shape):
                    running = False
            fall_time = current_time

        # 绘制元素
        draw_grid()
        draw_piece()
        # 显示得分
        score_text = font.render(f"得分: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.update()
        clock.tick(60)

    pygame.quit()

# ===================== 游戏主菜单（可视化界面） =====================
def game_launcher():
    # 创建主窗口
    root = tk.Tk()
    root.title("🎮 Python复古游戏机 v1.0")
    root.geometry("450x350")
    root.resizable(False, False)
    root.config(bg="#1a1a1a")

    # 字体设置
    font_title = ("微软雅黑", 18, "bold")
    font_btn = ("微软雅黑", 14)

    # 标题
    title_label = tk.Label(root, text="✨ 经典小游戏合集 ✨", font=font_title, fg="#ffd700", bg="#1a1a1a")
    title_label.pack(pady=30)

    # 按钮框架
    btn_frame = tk.Frame(root, bg="#1a1a1a")
    btn_frame.pack(pady=20)

    # 游戏按钮
    def run_game(game_func):
        root.destroy()  # 关闭菜单窗口
        game_func()     # 启动游戏

    btn1 = tk.Button(btn_frame, text="🐍 贪吃蛇", font=font_btn, width=15, height=2,
                    bg="#32cd32", fg="white", command=lambda: run_game(snake_game))
    btn1.grid(row=0, column=0, padx=15, pady=10)

    btn2 = tk.Button(btn_frame, text="✈️ 飞机大战", font=font_btn, width=15, height=2,
                    bg="#1e90ff", fg="white", command=lambda: run_game(plane_game))
    btn2.grid(row=0, column=1, padx=15, pady=10)

    btn3 = tk.Button(btn_frame, text="🧱 俄罗斯方块", font=font_btn, width=15, height=2,
                    bg="#ff6347", fg="white", command=lambda: run_game(tetris_game))
    btn3.grid(row=1, column=0, columnspan=2, pady=10)

    # 底部提示
    tip_label = tk.Label(root, text="💡 操作说明：方向键控制 | 空格发射（飞机大战）", 
                        font=("微软雅黑", 10), fg="#cccccc", bg="#1a1a1a")
    tip_label.pack(pady=10)

    # 运行主菜单
    root.mainloop()

# 程序入口
if __name__ == "__main__":
    game_launcher()
