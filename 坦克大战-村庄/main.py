import os
import sys
import pygame as py
import random
import math

# 资源统一用“脚本所在目录 + 相对路径”定位，换电脑、上传 GitHub 后都能正常运行
项目目录 = os.path.dirname(os.path.abspath(__file__))
图片目录 = os.path.join(项目目录, "assets", "images")
音频目录 = os.path.join(项目目录, "assets", "audio")

clock = py.time.Clock()
py.init()
x = 30
窗口 = py.display.set_mode((1000, 700))
py.display.set_caption("坦克大战——村庄")

背景 = py.image.load(os.path.join(图片目录, "background.png"))
# 添加音乐
py.mixer.music.load(os.path.join(音频目录, "bgm.ogg"))
py.mixer.music.play()
# 添加音效
音效1 = py.mixer.Sound(os.path.join(音频目录, "shoot.mp3"))

# 开火特效
# 颜色定义
BLACK   = (0, 0, 0)
RED     = (255, 0, 0)
ORANGE  = (255, 165, 0)
YELLOW  = (255, 255, 0)
WHITE   = (255, 255, 255)
COLORS  = [RED, ORANGE, YELLOW, WHITE,]


class 破片类:
    def __init__(self, x, y):
        self.x      = x
        self.y      = y
        # 随机生成速度向量
        方向角      = random.uniform(0, 2 * math.pi)
        速度        = random.uniform(2, 8)
        self.vx     = math.cos(方向角) * 速度
        self.vy     = math.sin(方向角) * 速度
        self.尺寸   = random.randint(2, 6)
        self.颜色   = random.choice(COLORS)
        self.寿命   = random.randint(30, 90)
        self.年龄   = 0

    def update(self):
        self.x += self.vx
        self.y += self.vy
        # 添加重力效果
        self.vy += 0.1
        # 更新年龄
        self.年龄 += 1
        # 随着时间推移，破片变小
        self.尺寸 = max(0, self.尺寸 - 0.05)

    def draw(self, surface):
        if self.尺寸 > 0:
            py.draw.circle(surface, self.颜色, (int(self.x), int(self.y)), int(self.尺寸))

    def is_dead(self):
        return self.年龄 >= self.寿命 or self.尺寸 <= 0


class 爆炸特效:
    def __init__(self, x, y, 强度=100):
        self.x          = x
        self.y          = y
        self.强度       = 强度
        self.破片集     = []
        self.生成破片()
        self.激活       = True

    def 生成破片(self):
        # 根据爆炸强度生成破片
        for _ in range(self.强度):
            self.破片集.append(破片类(self.x, self.y))

    def update(self):
        # 更新所有破片
        for 破片 in self.破片集[:]:
            破片.update()
            if 破片.is_dead():
                self.破片集.remove(破片)

        # 如果没有破片了，爆炸结束
        if len(self.破片集) == 0:
            self.激活 = False

    def draw(self, surface):
        for 破片 in self.破片集:
            破片.draw(surface)


炸点表   = []

# 分数
score = 0
font = py.font.Font('freesansbold.ttf', 32)


# 字体的设计
def show_score():
    global score
    text = f"Score:{score}"
    score_render = font.render(text, True, (0, 255, 0))
    窗口.blit(score_render, (10, 10))


# 坦克照片（已在打包前统一缩放到 100x100，这里直接加载）
玩家 = py.image.load(os.path.join(图片目录, "player_tank.png")).convert_alpha()
x = 900
y = 350

# 敌对坦克图片（已缩放到 100x100）
敌人图 = py.image.load(os.path.join(图片目录, "enemy_tank.png")).convert_alpha()


# 创建敌对坦克的类
class 敌人():
    def __init__(self):
        self.img = 敌人图
        self.X = random.randint(0, 50)
        self.Y = random.randint(50, 600)
        self.S = random.randint(1, 2)

    def move(self):
        self.X += self.S
        if self.X > 1000:
            self.reset()

    # 重置敌人位置
    def reset(self):
        self.X = random.randint(0, 50)
        self.Y = random.randint(50, 600)
        self.S = random.randint(1, 2)


敌人列表 = []
number_of_敌人 = 9
for _ in range(number_of_敌人):
    敌人列表.append(敌人())

# 子弹图片（已缩放到 30x30）
子弹图 = py.image.load(os.path.join(图片目录, "bullet.jpg")).convert_alpha()


class Bullet():
    def __init__(self, px, py_bullet):
        self.img = 子弹图
        self.x = px      # 接收玩家当前x
        self.y = py_bullet  # 接收玩家当前y
        self.step = 10


bullets = []


def 加载中文字体(字号):
    候选字体 = (
        os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", "simhei.ttf"),  # 黑体（Windows）
        os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", "msyh.ttc"),    # 微软雅黑（Windows）
        "/System/Library/Fonts/PingFang.ttc",                                          # 苹方（macOS）
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",                                # 文泉驿（Linux）
    )

    for 路径 in 候选字体:
        try:
            return py.font.Font(路径, 字号)
        except Exception:
            continue

    return py.font.SysFont(['simhei', 'microsoftyahei', 'simsun'], 字号)


def 显示开场字幕(文字, 停留秒数=2):
    大字 = 加载中文字体(54)
    小字 = 加载中文字体(26)
    开始时间 = py.time.get_ticks()
    总时长   = int(停留秒数 * 1000)

    遮罩 = py.Surface(窗口.get_size())
    遮罩.set_alpha(150)
    遮罩.fill(BLACK)

    文字图 = 大字.render(文字, True, RED)
    文字框 = 文字图.get_rect(center=(窗口.get_width() // 2, 窗口.get_height() // 2 - 20))
    提示图 = 小字.render("按任意键跳过", True, WHITE)
    提示框 = 提示图.get_rect(center=(窗口.get_width() // 2, 窗口.get_height() // 2 + 70))

    while True:
        # 时间到了就自动结束
        if py.time.get_ticks() - 开始时间 >= 总时长:
            return True

        for ev in py.event.get():
            if ev.type == py.QUIT:
                return False
            if ev.type == py.KEYDOWN or ev.type == py.MOUSEBUTTONDOWN:
                return True

        窗口.fill((227, 227, 227))
        窗口.blit(背景, (0, 0))
        窗口.blit(遮罩, (0, 0))
        窗口.blit(文字图, 文字框)
        窗口.blit(提示图, 提示框)
        py.display.update()
        clock.tick(60)


# 游戏主循环
is_running = True


if not 显示开场字幕("村庄正在被攻击！！！请抵御敌人保卫村庄", 2):
    is_running = False

while is_running:
    for ev in py.event.get():
        if ev.type == py.KEYDOWN:
            if ev.key == py.K_ESCAPE:
                is_running = False
            if ev.key == py.K_SPACE:
                print('发射子弹...')
                # 子弹从坦克位置生成，传入当前玩家坐标
                bullets.append(Bullet(x, y + 45))
                音效1.play()

    # 子弹-敌人碰撞检测
    for bullet in bullets.copy():
        bw = bullet.img.get_width()
        bh = bullet.img.get_height()
        hit_flag = False
        for B in 敌人列表:
            ew = B.img.get_width()
            eh = B.img.get_height()
            # 矩形碰撞
            if (bullet.x < B.X + ew and
                bullet.x + bw > B.X and
                bullet.y < B.Y + eh and
                bullet.y + bh > B.Y):
                # 打中敌人
                强度 = random.randint(300, 500)
                炸点表.append(爆炸特效(B.X + 15, B.Y + 60, 强度))
                敌人列表.remove(B)
                score += -100
                print("得分：", score)
                hit_flag = True
                break
        if hit_flag:
            bullets.remove(bullet)
            # 打掉一个敌人，立刻补一个新敌人，敌人数量保持9个
            敌人列表.append(敌人())

    # 更新子弹移动
    for b in bullets.copy():
        b.x -= b.step
        if b.x < 0:
            bullets.remove(b)

    # 玩家移动
    keys = py.key.get_pressed()
    if keys[py.K_UP]:
        y -= 5
    elif keys[py.K_DOWN]:
        y += 5

    if y > 600:
        y = 600
    if y < 0:
        y = 0

    # 绘制顺序：先背景，再画所有东西
    窗口.fill((227, 227, 227))
    窗口.blit(背景, (0, 0))
    窗口.blit(玩家, (x, y))

    # 绘制敌人
    for e in 敌人列表:
        e.move()
        窗口.blit(e.img, (e.X, e.Y))

    for b in bullets:
        窗口.blit(b.img, (b.x, b.y))

    # 绘制爆炸
    for 炸 in 炸点表[:]:
        炸.update()
        炸.draw(窗口)
        if not 炸.激活:
            炸点表.remove(炸)

    show_score()
    py.display.update()
    clock.tick(100)

py.quit()
