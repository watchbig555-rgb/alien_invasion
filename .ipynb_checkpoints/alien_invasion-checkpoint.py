import pygame
import sys 
from settings import Setting
from ship import Ship

class AlienInvasion:
	"""管理游戏资源 """
	def __init__(self):
		pygame.init()
		#创造ai_game的设置实例（可以设置屏幕的长宽，颜色）
		self.setting = Setting()
		#初始化屏幕
		self.screen = pygame.display.set_mode(
			(self.setting.screen_width,self.setting.screen_height))
		#初始化飞船
		self.ship = Ship(self)
		#写标题
		pygame.display.set_caption("Alien Invasion")


	def run_game(self):
		"""开始主循环"""
		while True:
			self._check_events()
			self._update_screen()
			self.ship.update()

	def _check_events(self):
		"""检查玩家行为"""
		#监视键盘鼠标
		for event in pygame.event.get():
			#退出方法
			if event.type == pygame.QUIT:
				sys.exit()
			#左右移动
			elif event.type == pygame.KEYDOWN:
				#按下开始移动
				if event.key == pygame.K_RIGHT:
					self.ship.moving_right = True
				if event.key == pygame.K_LEFT:
					self.ship.moving_left = True		
			elif event.type == pygame.KEYUP:
				#松开结束
				if event.key == pygame.K_RIGHT:
					self.ship.moving_right = False
				if event.key == pygame.K_LEFT:
					self.ship.moving_left = False
			
	def _update_screen(self):
		"""更新图像"""
		#绘制屏幕
		self.screen.fill(self.setting.bg_color)	
		self.ship.blitme()
		#刷新屏幕
		pygame.display.flip()


if __name__ == '__main__':
	ai = AlienInvasion()
	ai.run_game()