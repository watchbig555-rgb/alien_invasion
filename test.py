import pygame
pygame.init()

screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)  # 创建窗口
running = True

while running:
    for event in pygame.event.get():          # 必须遍历事件队列
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:    # 捕获按键按下事件
            # 打印按键的名称（如 "a"、"q"、"space"）
            print(f"按下了：{pygame.key.name(event.key)}")
            if event.key == pygame.ESPACE:
                running = False

pygame.quit()