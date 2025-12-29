from settings import *

class Player:
    def __init__(self, start_x, start_y):
        self.grid_x = start_x
        self.grid_y = start_y
        self.stats = {
            "HP": 100, 
            "Stamina": 100
        }
        self.max_stamina = 100  # Stamina tối đa (giảm khi dùng H)
        self.pixel_x = self.grid_x * TILE_SIZE
        self.pixel_y = self.grid_y * TILE_SIZE
        self.is_sprinting = False

    def move(self, dx, dy, map_data, game_log, sprint=False):
        # Kiểm tra sprint
        if sprint and self.stats["Stamina"] >= SPRINT_STAMINA_COST:
            self.is_sprinting = True
            self.stats["Stamina"] -= SPRINT_STAMINA_COST
        else:
            self.is_sprinting = False
        
        target_x = self.grid_x + dx
        target_y = self.grid_y + dy
        
        # Kiểm tra biên map
        if 0 <= target_x < MAP_WIDTH and 0 <= target_y < MAP_HEIGHT:
            tile = map_data[target_y][target_x]
            # Kiểm tra chướng ngại vật (Nước, Cây - ví dụ cây coi như ko đi qua được)
            if tile not in [TILE_WATER, TILE_TREE]:
                self.grid_x = target_x
                self.grid_y = target_y
                
                # Kiểm tra nhặt vật phẩm hồi máu
                if tile == TILE_HEALTH:
                    self.stats["HP"] = min(100, self.stats["HP"] + HEALTH_RESTORE)
                    map_data[target_y][target_x] = TILE_GRASS
                    game_log.append(f"Hồi máu! +{HEALTH_RESTORE} HP")
                    if len(game_log) > 10:
                        game_log.pop(0)
                
                # Kiểm tra nhặt hộp hồi Stamina
                if tile == TILE_STAMINA:
                    self.stats["Stamina"] = min(self.max_stamina + 10, self.stats["Stamina"] + 10)
                    self.max_stamina = min(100, self.max_stamina + 10)  # Tăng max stamina
                    map_data[target_y][target_x] = TILE_GRASS
                    game_log.append("Hồi Stamina! +10 Stamina")
                    if len(game_log) > 10:
                        game_log.pop(0)
                
                return True
        return False

    def update(self):
        target_pixel_x = self.grid_x * TILE_SIZE
        target_pixel_y = self.grid_y * TILE_SIZE
        
        # Interpolation (Smooth movement) - nhanh hơn khi sprint
        speed = 0.3 if self.is_sprinting else 0.2
        self.pixel_x += (target_pixel_x - self.pixel_x) * speed
        self.pixel_y += (target_pixel_y - self.pixel_y) * speed
        
        # Hồi stamina (chỉ hồi đến max_stamina)
        if self.stats["Stamina"] < self.max_stamina:
            self.stats["Stamina"] = min(self.max_stamina, self.stats["Stamina"] + STAMINA_REGEN)

