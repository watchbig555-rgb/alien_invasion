class Settings:
	"""存储设置的类"""

	def __init__(self):
		"""初始化设置"""
		#屏幕设置
		self.screen_width = 1200
		self.screen_height = 700
		self.bg_color = (230,230,230)
		self.ship_speed = 1.5 
		self.bullet_speed = 1.0
		self.bullet_height = 15
		self.bullet_width = 6
		self.bullet_color = (60,60,60)