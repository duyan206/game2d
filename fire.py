import random
from settings import *

class FireSystem:
    def __init__(self):
        self.fire_tiles = set()  # Set of (col, row) that are on fire
        self.last_spread_time = 0
        self.fire_started = False
        self.game_start_time = 0
    
    def start_fire(self, map_data, game_time):
        """Bắt đầu đám cháy tại một vị trí ngẫu nhiên trên đảo"""
        if self.fire_started:
            return
        
        self.game_start_time = game_time
        
        # Tìm một ô cỏ hoặc cây ngẫu nhiên để bắt đầu cháy
        valid_tiles = []
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                if map_data[row][col] in [TILE_GRASS, TILE_TREE, TILE_FLOWER]:
                    valid_tiles.append((col, row))
        
        if valid_tiles:
            start_pos = random.choice(valid_tiles)
            self.fire_tiles.add(start_pos)
            self.fire_started = True
            self.last_spread_time = game_time
            print(f"🔥 Lửa bùng phát tại ({start_pos[0]}, {start_pos[1]})!")
    
    def update(self, map_data, game_time):
        """Cập nhật và lan rộng lửa"""
        if not self.fire_started:
            # Kiểm tra xem đã đến lúc bắt đầu cháy chưa
            if game_time > FIRE_START_DELAY:
                self.start_fire(map_data, game_time)
            return
        
        # Kiểm tra thời gian lan lửa
        if game_time - self.last_spread_time < FIRE_SPREAD_INTERVAL:
            return
        
        self.last_spread_time = game_time
        
        # Lan lửa sang các ô lân cận
        new_fire_tiles = set()
        for (col, row) in self.fire_tiles:
            # Kiểm tra 4 hướng
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                new_col, new_row = col + dx, row + dy
                
                # Kiểm tra biên
                if 0 <= new_col < MAP_WIDTH and 0 <= new_row < MAP_HEIGHT:
                    tile = map_data[new_row][new_col]
                    # Chỉ lan sang cỏ, cây, hoa (không lan sang nước, cát)
                    if tile in [TILE_GRASS, TILE_TREE, TILE_FLOWER]:
                        if (new_col, new_row) not in self.fire_tiles:
                            # 50% cơ hội lan sang
                            if random.random() < 0.5:
                                new_fire_tiles.add((new_col, new_row))
        
        # Thêm các ô mới bị cháy
        self.fire_tiles.update(new_fire_tiles)
        
        # Cập nhật map_data để hiển thị lửa
        for (col, row) in self.fire_tiles:
            map_data[row][col] = TILE_FIRE
    
    def check_player_damage(self, player, game_time):
        """Kiểm tra xem player có đang đứng trong lửa không"""
        player_tile = (player.grid_x, player.grid_y)
        if player_tile in self.fire_tiles:
            return True
        return False
