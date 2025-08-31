import pygame
import sys 
from settings import Settings
from ship import Ship
from bullet import Bullet

class AlienInvasion:
	"""管理游戏资源 """
	def __init__(self):
		pygame.init()
		#创造ai_game的设置实例（可以设置屏幕的长宽，颜色）
		self.settings = Settings()
		#初始化屏幕
		self.screen = pygame.display.set_mode((self.settings.screen_width,self.settings.screen_height))
		#初始化飞船
		self.ship = Ship(self)
		#初始化子弹
		self.bullets = pygame.sprite.Group()
		#写标题
		pygame.display.set_caption("Alien Invasion")
		pygame.display.set_caption('aaaa')

	def run_game(self):
		"""开始主循环"""
		while True:
			self._check_events()
			self._update_screen()
			self.ship.update()
			self.bullets.update()
			for bullet in self.bullets.copy():
				if bullet.rect.bottom <= 0 :
					self.bullets.remove(bullet)

	def _check_events(self):
		"""检查玩家行为"""
		#监视键盘鼠标
		for event in pygame.event.get():
			#退出方法
			if event.type == pygame.QUIT:
				sys.exit()
			elif event.type == pygame.KEYDOWN:
				#按下
				self._check_keydown_events(event)	
			elif event.type == pygame.KEYUP:
				#松开
				self._check_keyup_events(event)
			
	
	def _check_keydown_events(self,event):
		if event.key == pygame.K_RIGHT:
			self.ship.moving_right = True
		elif event.key == pygame.K_LEFT:
			self.ship.moving_left = True
		elif event.key == pygame.K_UP:
			self.ship.moving_up = True
		elif event.key == pygame.K_DOWN:
			self.ship.moving_down = True
		elif event.key == pygame.K_q:
			sys.exit()
		elif event.key == pygame.K_SPACE:
			self._fire_bullet()

	def _check_keyup_events(self,event):
		if event.key == pygame.K_RIGHT:
			self.ship.moving_right = False
		elif event.key == pygame.K_LEFT:
			self.ship.moving_left = False
		elif event.key == pygame.K_UP:
			self.ship.moving_up = False
		elif event.key == pygame.K_DOWN:
			self.ship.moving_down = False

	def _fire_bullet(self):
		new_bulet = Bullet(self)
		self.bullets.add(new_bulet)

	def _update_screen(self):
		"""更新图像"""
		#绘制屏幕
		self.screen.fill(self.settings.bg_color)	
		self.ship.blitme()
		for bullet in self.bullets.sprites():
			bullet.draw_bullet()
		#刷新屏幕
		pygame.display.flip()

if __name__ == '__main__':
	ai = AlienInvasion()
	ai.run_game()