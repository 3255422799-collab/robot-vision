"""Day 3：pygame 仿真小车（参考答案版）。
用法：PyCharm 里右键 Run。

两种玩法：
1. 手动开：方向键 ↑前进 ↓后退 ←左转 →右转
2. 模拟"大脑发指令"：按 A=LEFT、D=RIGHT、S=STOP，
   小车会自动执行 0.6 秒——这就是以后 YOLO 指挥小车的方式！

看懂重点：
- Car 类：小车的状态（位置、朝向）+ 动作（前进、转向）
- decide() 函数：把 LEFT/RIGHT/STOP 翻译成动作，
  以后 day2_yolo.py 算出的方位就直接喂给它，闭环就通了。
"""

import math
import pygame

# ---------- 基本参数 ----------
WIDTH, HEIGHT = 640, 480
FPS = 60
BG = (30, 30, 30)
CAR_COLOR = (0, 200, 120)
TEXT_COLOR = (230, 230, 230)

SPEED = 150.0        # 前进速度：像素/秒
TURN_SPEED = 120.0   # 转向速度：度/秒
CMD_DURATION = 0.6   # 一条指令自动执行的时长（秒）


class Car:
    """小车：记住自己在哪、朝哪，并会执行动作。"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = -90.0  # 朝向角度，-90 表示朝屏幕上方

    def forward(self, dt, direction=1):
        """沿当前朝向前进 dt 秒（direction=-1 就是倒车）。"""
        rad = math.radians(self.angle)
        self.x += math.cos(rad) * SPEED * dt * direction
        self.y += math.sin(rad) * SPEED * dt * direction
        # 开出边界就从另一边回来（贪吃蛇式穿墙）
        self.x %= WIDTH
        self.y %= HEIGHT

    def turn(self, dt, direction):
        """转向：direction=+1 顺时针（右），-1 逆时针（左）。"""
        self.angle += TURN_SPEED * dt * direction

    def draw(self, screen):
        """把小车画成一个带朝向的三角形。"""
        rad = math.radians(self.angle)
        nose = (self.x + math.cos(rad) * 18,
                self.y + math.sin(rad) * 18)
        left = (self.x + math.cos(rad + 2.5) * 12,
                self.y + math.sin(rad + 2.5) * 12)
        right = (self.x + math.cos(rad - 2.5) * 12,
                 self.y + math.sin(rad - 2.5) * 12)
        pygame.draw.polygon(screen, CAR_COLOR, [nose, left, right])


def decide(car, cmd, dt):
    """决策模块：把指令字符串翻译成小车动作。
    这就是"感知→决策→控制"里的决策层，
    以后 YOLO 给出 LEFT/RIGHT/CENTER，直接传进来即可。
    """
    if cmd == "LEFT":
        car.turn(dt, -1)
    elif cmd == "RIGHT":
        car.turn(dt, +1)
    elif cmd == "STOP":
        pass  # 什么都不做 = 停
    else:  # FORWARD 或其他
        car.forward(dt)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("day3 sim car")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 18)

    car = Car(WIDTH / 2, HEIGHT / 2)
    cmd = "STOP"       # 当前自动指令
    cmd_timer = 0.0    # 指令剩余时间

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0  # 距上一帧过了多少秒

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # 模拟大脑发指令（以后由 YOLO 触发）
                elif event.key == pygame.K_a:
                    cmd, cmd_timer = "LEFT", CMD_DURATION
                elif event.key == pygame.K_d:
                    cmd, cmd_timer = "RIGHT", CMD_DURATION
                elif event.key == pygame.K_s:
                    cmd, cmd_timer = "STOP", CMD_DURATION

        if cmd_timer > 0:
            # 自动模式：执行指令一小段时间
            decide(car, cmd, dt)
            cmd_timer -= dt
        else:
            # 手动模式：方向键开车
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                car.forward(dt)
            if keys[pygame.K_DOWN]:
                car.forward(dt, direction=-1)
            if keys[pygame.K_LEFT]:
                car.turn(dt, -1)
            if keys[pygame.K_RIGHT]:
                car.turn(dt, +1)
            cmd = "MANUAL"

        screen.fill(BG)
        car.draw(screen)
        info = font.render(
            f"cmd: {cmd:<7} arrows=drive  A/D/S=LEFT/RIGHT/STOP  ESC=quit",
            True, TEXT_COLOR)
        screen.blit(info, (10, 10))
        pygame.display.flip()

    pygame.quit()
    print("bye～")


if __name__ == "__main__":
    main()