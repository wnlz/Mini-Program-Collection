import pygame
import random
import sys

# 初始化 Pygame
pygame.init()

# 常量定义
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# 创建窗口
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("飞机大战 - 教学版")
clock = pygame.time.Clock()

# 玩家飞机：使用 pygame.sprite.Sprite 创建玩家类。用多边形绘制三角形飞机，并处理边界限制。
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)  # 透明背景
        # 绘制三角形（顶点：上、左下、右下）
        points = [(20, 0), (0, 40), (40, 40)]
        pygame.draw.polygon(self.image, GREEN, points)
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 20
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < SCREEN_HEIGHT:
            self.rect.y += self.speed

# 子弹：子弹是一个小矩形，向上移动，超出屏幕则自动移除。
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -8

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()   # 超出屏幕则销毁

# 敌机：敌机为红色圆形，随机生成水平位置，向下移动。
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(self.image, RED, (15, 15), 15)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randint(-100, -40)
        self.speed = random.randint(2, 5)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

# 背景星星效果：创建星星列表，每帧移动并重新绘制，增强游戏动感。
stars = []
for _ in range(100):
    x = random.randint(0, SCREEN_WIDTH)
    y = random.randint(0, SCREEN_HEIGHT)
    stars.append([x, y, random.randint(1, 3)])  # 每个星星：x, y, 速度

# 游戏主循环与碰撞检测
# 初始化精灵组
all_sprites = pygame.sprite.Group()
bullets = pygame.sprite.Group()
enemies = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

score = 0
font = pygame.font.Font(None, 36)

# 射击冷却
shoot_delay = 300  # 毫秒
last_shot = pygame.time.get_ticks()

running = True
game_over = False

while running:
    clock.tick(FPS)

    # --- 事件处理 ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                now = pygame.time.get_ticks()
                if now - last_shot > shoot_delay:
                    last_shot = now
                    bullet = Bullet(player.rect.centerx, player.rect.top)
                    all_sprites.add(bullet)
                    bullets.add(bullet)
            if event.key == pygame.K_r and game_over:
                # 重置游戏
                game_over = False
                score = 0
                all_sprites.empty()
                bullets.empty()
                enemies.empty()
                player = Player()
                all_sprites.add(player)
                # 清空已有敌人
                continue

    if not game_over:
        # --- 更新 ---
        all_sprites.update()

        # 随机生成敌人
        if random.randint(1, 50) == 1:
            enemy = Enemy()
            all_sprites.add(enemy)
            enemies.add(enemy)

        # 子弹 vs 敌机碰撞
        hits = pygame.sprite.groupcollide(bullets, enemies, True, True)
        for hit in hits:
            score += 10

        # 玩家 vs 敌机碰撞（游戏结束）
        if pygame.sprite.spritecollide(player, enemies, False):
            game_over = True

    # --- 绘制 ---
    screen.fill(BLACK)

    # 绘制星星
    for star in stars:
        star[1] += star[2]
        if star[1] > SCREEN_HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, SCREEN_WIDTH)
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), 1)

    all_sprites.draw(screen)

    # 显示得分
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        # 显示游戏结束文字
        go_text = font.render("GAME OVER - Press R to Restart", True, RED)
        text_rect = go_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        screen.blit(go_text, text_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()