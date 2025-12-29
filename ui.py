import pygame
from settings import *
from utils import draw_text
from score import format_time

class UI:
    def __init__(self, screen):
        self.screen = screen
        
        # Rects
        self.rect_left = pygame.Rect(0, 0, SIDEBAR_WIDTH, TOTAL_SCREEN_HEIGHT)
        self.rect_viewport = pygame.Rect(SIDEBAR_WIDTH, 0, VIEWPORT_WIDTH, TOTAL_SCREEN_HEIGHT)
        self.rect_right = pygame.Rect(SIDEBAR_WIDTH + VIEWPORT_WIDTH, 0, SIDEBAR_WIDTH, TOTAL_SCREEN_HEIGHT)
        
        self.viewport_area = self.screen.subsurface(self.rect_viewport)

    def draw_menu(self, font_menu, font_body, font_title, start_button_rect, mouse_pos, high_score=0):
        self.screen.fill(COLOR_MENU_BG)
        
        draw_text(self.screen, "ĐẢO HOANG SINH TỒN", TOTAL_SCREEN_WIDTH // 2, 120, font_menu, COLOR_TEXT_TITLE, center=True)
        draw_text(self.screen, "Nhấn nút bên dưới để bắt đầu", TOTAL_SCREEN_WIDTH // 2, 190, font_body, COLOR_TEXT_BODY, center=True)
        
        # Hiển thị kỷ lục
        if high_score > 0:
            high_str = format_time(high_score)
            draw_text(self.screen, f"Kỷ lục: {high_str}", TOTAL_SCREEN_WIDTH // 2, 240, font_title, (255, 215, 0), center=True)
        else:
            draw_text(self.screen, "Chưa có kỷ lục", TOTAL_SCREEN_WIDTH // 2, 240, font_title, (150, 150, 150), center=True)

        # Button logic
        if start_button_rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, COLOR_BTN_HOVER, start_button_rect, border_radius=10)
        else:
            pygame.draw.rect(self.screen, COLOR_BTN_NORMAL, start_button_rect, border_radius=10)
        
        pygame.draw.rect(self.screen, (255,255,255), start_button_rect, 2, border_radius=10)
        draw_text(self.screen, "BẮT ĐẦU", start_button_rect.centerx, start_button_rect.centery, font_title, COLOR_BTN_TEXT, center=True)

    def draw_game_screen(self, player, map_data, camera_x, camera_y, game_assets, game_log, fonts, game_time):
        # fonts = (font_title, font_body)
        font_title, font_body = fonts

        # 1. Clear Screen
        self.screen.fill(COLOR_BG_SIDEBAR)
        self.viewport_area.fill((0,0,0))

        # 2. Draw Map Layer
        start_col = int(camera_x // TILE_SIZE)
        end_col = int((camera_x + VIEWPORT_WIDTH) // TILE_SIZE) + 1
        start_row = int(camera_y // TILE_SIZE)
        end_row = int((camera_y + VIEWPORT_HEIGHT) // TILE_SIZE) + 1
        
        start_col = max(0, start_col)
        end_col = min(MAP_WIDTH, end_col)
        start_row = max(0, start_row)
        end_row = min(MAP_HEIGHT, end_row)

        for row in range(start_row, end_row):
            for col in range(start_col, end_col):
                tile = map_data[row][col]
                dx = (col * TILE_SIZE) - camera_x
                dy = (row * TILE_SIZE) - camera_y
                
                img = game_assets.get(tile)
                if img:
                    # Water Shimmer Effect
                    if tile == TILE_WATER:
                        # Simple shimmer by varying alpha or color slightly
                        shimmer = (game_time // 200) % 2 == 0
                        if shimmer and (col + row)%2 == 0:
                            # Draw a slightly brighter overlay
                            self.viewport_area.blit(img, (dx, dy))
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((255, 255, 255, 30))
                            self.viewport_area.blit(s, (dx, dy))
                        else:
                            self.viewport_area.blit(img, (dx, dy))
                            
                    elif tile == TILE_TREE or tile == TILE_FLOWER: 
                        # Vẽ nền cỏ dưới cây hoặc hoa
                        g_img = game_assets.get(TILE_GRASS)
                        if g_img: 
                            self.viewport_area.blit(g_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                    
                    elif tile == TILE_FIRE:
                        # Vẽ nền cỏ dưới lửa + hiệu ứng nhấp nháy
                        g_img = game_assets.get(TILE_GRASS)
                        if g_img:
                            self.viewport_area.blit(g_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                        # Hiệu ứng nhấp nháy lửa
                        flicker = (game_time // 100) % 3
                        if flicker == 0:
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((255, 100, 0, 40))
                            self.viewport_area.blit(s, (dx, dy))
                    
                    elif tile == TILE_PIECE:
                        # Vẽ nền cỏ dưới mảnh ghép + hiệu ứng lấp lánh
                        g_img = game_assets.get(TILE_GRASS)
                        if g_img:
                            self.viewport_area.blit(g_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                        # Hiệu ứng lấp lánh
                        sparkle = (game_time // 300) % 2
                        if sparkle == 0:
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((255, 255, 100, 50))
                            self.viewport_area.blit(s, (dx, dy))
                    
                    elif tile == TILE_HEALTH:
                        # Vẽ nền cỏ dưới vật phẩm hồi máu + hiệu ứng pulse
                        g_img = game_assets.get(TILE_GRASS)
                        if g_img:
                            self.viewport_area.blit(g_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                        # Hiệu ứng pulse xanh
                        pulse = (game_time // 400) % 2
                        if pulse == 0:
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((0, 255, 100, 40))
                            self.viewport_area.blit(s, (dx, dy))
                    
                    elif tile == TILE_BOAT:
                        # Vẽ nền cát dưới thuyền + hiệu ứng vàng nổi bật
                        sand_img = game_assets.get(TILE_SAND)
                        if sand_img:
                            self.viewport_area.blit(sand_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                        # Hiệu ứng highlight thuyền
                        highlight = (game_time // 500) % 2
                        if highlight == 0:
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((255, 255, 0, 30))
                            self.viewport_area.blit(s, (dx, dy))
                    
                    elif tile == TILE_ROCK:
                        # Vẽ nền nước dưới đá ngầm
                        water_img = game_assets.get(TILE_WATER)
                        if water_img:
                            self.viewport_area.blit(water_img, (dx, dy))
                        self.viewport_area.blit(img, (dx, dy))
                    
                    elif tile == TILE_STAMINA:
                        # Vẽ nền cỏ dưới hộp Stamina + hiệu ứng xanh cyan
                        g_img = game_assets.get(TILE_GRASS)
                        if g_img:
                            self.viewport_area.blit(g_img, (dx, dy))
                        # Vẽ hộp Stamina (màu xanh cyan nếu không có ảnh)
                        if img:
                            self.viewport_area.blit(img, (dx, dy))
                        else:
                            pygame.draw.rect(self.viewport_area, (0, 200, 255), 
                                           (dx + 10, dy + 10, TILE_SIZE - 20, TILE_SIZE - 20))
                        # Hiệu ứng pulse xanh cyan
                        pulse = (game_time // 350) % 2
                        if pulse == 0:
                            s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                            s.fill((0, 200, 255, 50))
                            self.viewport_area.blit(s, (dx, dy))
                    
                    else:
                        self.viewport_area.blit(img, (dx, dy))
                else:
                    color = COLORS.get(tile, (255,255,255))
                    pygame.draw.rect(self.viewport_area, color, (dx, dy, TILE_SIZE, TILE_SIZE))

        # 3. Draw Player (Smooth position)
        px = player.pixel_x - camera_x
        py = player.pixel_y - camera_y
        
        p_img = game_assets.get("player")
        if p_img:
            self.viewport_area.blit(p_img, (px, py))
        else:
            pygame.draw.rect(self.viewport_area, PLAYER_COLOR, (px+5, py+5, 30, 30))

        # 4. Day/Night Overlay
        # Calculate darkness based on time
        # Cycle: 0 -> DAY_DURATION
        cycle_pos = game_time % DAY_DURATION
        half_day = DAY_DURATION // 2
        
        if cycle_pos < half_day:
            # Morning/Day: Getting brighter -> full bright
            factor = 1.0 - (cycle_pos / half_day) # 1 -> 0
            if cycle_pos > half_day * 0.8: # Evening start
                factor = (cycle_pos - (half_day * 0.8)) / (half_day * 0.2)
            else:
                factor = 0 # Full Day
        else:
            # Night: Getting dark -> full dark -> bright
            night_pos = cycle_pos - half_day
            if night_pos < half_day * 0.2: # Dusk
                factor = night_pos / (half_day * 0.2)
            elif night_pos > half_day * 0.8: # Dawn
                factor = 1.0 - ((night_pos - (half_day * 0.8)) / (half_day * 0.2))
            else:
                factor = 1.0 # Full Night
        
        alpha = int(factor * MAX_DARKNESS)
        if alpha > 0:
            overlay = pygame.Surface((VIEWPORT_WIDTH, VIEWPORT_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 20, alpha)) # Dark blue-ish tint
            self.viewport_area.blit(overlay, (0, 0))

        # 5. Draw Borders & Sidebars
        pygame.draw.rect(self.screen, COLOR_BORDER, self.rect_viewport, 3)
        
        # Sidebar Left (Stats)
        draw_text(self.screen, "THÔNG TIN", self.rect_left.x+20, 20, font_title, COLOR_TEXT_TITLE)
        pygame.draw.line(self.screen, COLOR_BORDER, (10, 60), (SIDEBAR_WIDTH-10, 60), 2)
        y_pos = 80
        for k, v in player.stats.items():
            draw_text(self.screen, f"{k}: {v}", self.rect_left.x+20, y_pos, font_body, COLOR_TEXT_BODY)
            y_pos += 30
            
        # Sidebar Right (Log)
        draw_text(self.screen, "NHẬT KÝ", self.rect_right.x+20, 20, font_title, COLOR_TEXT_TITLE)
        pygame.draw.line(self.screen, COLOR_BORDER, (self.rect_right.x+10, 60), (self.rect_right.right-10, 60), 2)
        y_pos = 80
        for log in game_log:
            draw_text(self.screen, log, self.rect_right.x+20, y_pos, font_body, COLOR_TEXT_BODY)
            y_pos += 25

    def draw_minimap(self, map_data, player):
        # Tạo surface cho minimap
        minimap = pygame.Surface((MINIMAP_WIDTH, MINIMAP_HEIGHT))
        minimap.fill((0, 0, 0))
        
        # Tỉ lệ thu nhỏ
        scale_x = MINIMAP_WIDTH / (MAP_WIDTH * TILE_SIZE)
        scale_y = MINIMAP_HEIGHT / (MAP_HEIGHT * TILE_SIZE)
        
        # Kích thước mỗi ô trên minimap
        mini_tile_w = max(1, int(TILE_SIZE * scale_x))
        mini_tile_h = max(1, int(TILE_SIZE * scale_y))
        
        # Vẽ từng ô
        for row in range(MAP_HEIGHT):
            for col in range(MAP_WIDTH):
                tile = map_data[row][col]
                color = COLORS.get(tile, (100, 100, 100))
                
                mx = int(col * TILE_SIZE * scale_x)
                my = int(row * TILE_SIZE * scale_y)
                pygame.draw.rect(minimap, color, (mx, my, mini_tile_w, mini_tile_h))
        
        # Vẽ vị trí player (chấm đỏ)
        px = int(player.pixel_x * scale_x)
        py = int(player.pixel_y * scale_y)
        pygame.draw.circle(minimap, (255, 0, 0), (px, py), 4)
        
        # Viền minimap
        pygame.draw.rect(minimap, COLOR_BORDER, (0, 0, MINIMAP_WIDTH, MINIMAP_HEIGHT), 2)
        
        # Vẽ lên viewport (góc trên bên trái của viewport)
        self.viewport_area.blit(minimap, (MINIMAP_X, MINIMAP_Y))
    
    def draw_boat_on_minimap(self, boat_position):
        """Vẽ icon thuyền trên minimap"""
        if boat_position:
            scale_x = MINIMAP_WIDTH / (MAP_WIDTH * TILE_SIZE)
            scale_y = MINIMAP_HEIGHT / (MAP_HEIGHT * TILE_SIZE)
            
            bx = int(boat_position[0] * TILE_SIZE * scale_x) + MINIMAP_X
            by = int(boat_position[1] * TILE_SIZE * scale_y) + MINIMAP_Y
            
            # Vẽ icon thuyền (hình tam giác + thanh ngang)
            pygame.draw.polygon(self.viewport_area, (139, 90, 43), [
                (bx, by - 5),
                (bx - 5, by + 5),
                (bx + 5, by + 5)
            ])
            pygame.draw.circle(self.viewport_area, (255, 255, 0), (bx, by), 6, 2)

    def draw_game_over(self, font_menu, font_title, retry_btn, home_btn, mouse_pos):
        # Nền tối mờ
        overlay = pygame.Surface((TOTAL_SCREEN_WIDTH, TOTAL_SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        # Chữ END GAME to đùng
        draw_text(self.screen, "END GAME", TOTAL_SCREEN_WIDTH // 2, 180, font_menu, (255, 50, 50), center=True)
        draw_text(self.screen, "Bạn đã bị thiêu cháy!", TOTAL_SCREEN_WIDTH // 2, 260, font_title, COLOR_TEXT_BODY, center=True)
        
        # Nút Chơi lại
        if retry_btn.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, COLOR_BTN_HOVER, retry_btn, border_radius=10)
        else:
            pygame.draw.rect(self.screen, COLOR_BTN_NORMAL, retry_btn, border_radius=10)
        pygame.draw.rect(self.screen, (255,255,255), retry_btn, 2, border_radius=10)
        draw_text(self.screen, "CHƠI LẠI", retry_btn.centerx, retry_btn.centery, font_title, COLOR_BTN_TEXT, center=True)
        
        # Nút Trang chủ
        if home_btn.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, (200, 100, 0), home_btn, border_radius=10)
        else:
            pygame.draw.rect(self.screen, (150, 75, 0), home_btn, border_radius=10)
        pygame.draw.rect(self.screen, (255,255,255), home_btn, 2, border_radius=10)
        draw_text(self.screen, "TRANG CHỦ", home_btn.centerx, home_btn.centery, font_title, COLOR_BTN_TEXT, center=True)

    def draw_rescue_ui(self, rescue_system, font_title, font_body, mouse_pos, game_time):
        # Hiển thị số mảnh ghép đã thu thập
        pieces_text = f"Mảnh ghép: {rescue_system.pieces_collected}/{TOTAL_PIECES}"
        draw_text(self.screen, pieces_text, self.rect_left.x + 20, 200, font_body, COLOR_TEXT_TITLE)
        
        # Hiển thị trạng thái pháo
        if rescue_system.flare_activated and not rescue_system.flare_fired:
            draw_text(self.viewport_area, "ĐANG BẮN PHÁO...", VIEWPORT_WIDTH // 2, 100, font_title, (255, 255, 0), center=True)
        
        # Hiển thị thuyền đang đến
        if rescue_system.boat_arriving and not rescue_system.boat_arrived:
            remaining = (BOAT_ARRIVAL_TIME - (game_time - rescue_system.boat_arrival_start)) // 1000
            draw_text(self.viewport_area, f"Thuyền đến trong: {remaining}s", VIEWPORT_WIDTH // 2, 50, font_body, (255, 255, 255), center=True)
        
        # Hiển thị nút lên thuyền
        if rescue_system.near_boat:
            progress = rescue_system.get_board_progress(game_time)
            
            # Thanh tiến độ
            bar_width = 200
            bar_height = 30
            bar_x = (VIEWPORT_WIDTH - bar_width) // 2
            bar_y = VIEWPORT_HEIGHT - 100
            
            pygame.draw.rect(self.viewport_area, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height))
            pygame.draw.rect(self.viewport_area, (0, 200, 0), (bar_x, bar_y, int(bar_width * progress), bar_height))
            pygame.draw.rect(self.viewport_area, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 2)
            
            if rescue_system.can_board:
                draw_text(self.viewport_area, "NHẤN ĐỂ LÊN THUYỀN!", VIEWPORT_WIDTH // 2, bar_y - 30, font_title, (0, 255, 0), center=True)
            else:
                draw_text(self.viewport_area, "Đang lên thuyền...", VIEWPORT_WIDTH // 2, bar_y - 30, font_body, (255, 255, 255), center=True)

    def draw_win_screen(self, font_menu, font_title, retry_btn, home_btn, mouse_pos, survival_time=0, high_score=0, is_new_record=False):
        # Nền tối mờ
        overlay = pygame.Surface((TOTAL_SCREEN_WIDTH, TOTAL_SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 50, 0, 200))  # Xanh lá tối
        self.screen.blit(overlay, (0, 0))
        
        # Chữ VICTORY to đùng
        draw_text(self.screen, "VICTORY!", TOTAL_SCREEN_WIDTH // 2, 140, font_menu, (255, 215, 0), center=True)
        draw_text(self.screen, "Bạn đã sống sót và thoát khỏi đảo!", TOTAL_SCREEN_WIDTH // 2, 210, font_title, COLOR_TEXT_BODY, center=True)
        
        # Hiển thị thời gian sinh tồn
        time_str = format_time(survival_time)
        high_str = format_time(high_score)
        draw_text(self.screen, f"Thời gian: {time_str}", TOTAL_SCREEN_WIDTH // 2, 270, font_title, (255, 255, 255), center=True)
        
        if is_new_record:
            draw_text(self.screen, "KỶ LỤC MỚI!", TOTAL_SCREEN_WIDTH // 2, 310, font_title, (255, 215, 0), center=True)
        else:
            draw_text(self.screen, f"Kỷ lục: {high_str}", TOTAL_SCREEN_WIDTH // 2, 310, font_title, COLOR_TEXT_TITLE, center=True)
        
        # Nút Chơi lại
        if retry_btn.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, COLOR_BTN_HOVER, retry_btn, border_radius=10)
        else:
            pygame.draw.rect(self.screen, COLOR_BTN_NORMAL, retry_btn, border_radius=10)
        pygame.draw.rect(self.screen, (255,255,255), retry_btn, 2, border_radius=10)
        draw_text(self.screen, "CHƠI LẠI", retry_btn.centerx, retry_btn.centery, font_title, COLOR_BTN_TEXT, center=True)
        
        # Nút Trang chủ
        if home_btn.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, (200, 100, 0), home_btn, border_radius=10)
        else:
            pygame.draw.rect(self.screen, (150, 75, 0), home_btn, border_radius=10)
        pygame.draw.rect(self.screen, (255,255,255), home_btn, 2, border_radius=10)
        draw_text(self.screen, "TRANG CHỦ", home_btn.centerx, home_btn.centery, font_title, COLOR_BTN_TEXT, center=True)

    def draw_survival_time(self, survival_time, high_score, font_body):
        # Hiển thị thời gian sống sót ở góc trên phải viewport
        time_str = format_time(survival_time)
        high_str = format_time(high_score)
        
        # Nền tối
        bg_rect = pygame.Rect(VIEWPORT_WIDTH - 130, 10, 120, 55)
        pygame.draw.rect(self.viewport_area, (0, 0, 0, 150), bg_rect, border_radius=5)
        pygame.draw.rect(self.viewport_area, COLOR_BORDER, bg_rect, 2, border_radius=5)
        
        draw_text(self.viewport_area, f"{time_str}", VIEWPORT_WIDTH - 70, 25, font_body, (255, 255, 255), center=True)
        draw_text(self.viewport_area, f"{high_str}", VIEWPORT_WIDTH - 70, 50, font_body, COLOR_TEXT_TITLE, center=True)

    def draw_helper_paths(self, path_helper, camera_x, camera_y, game_time):
        """Vẽ đường đi DFS/BFS và cảnh báo nguy hiểm"""
        
        # 1. Vẽ cảnh báo lửa lan (cam nhấp nháy)
        danger_tiles = path_helper.get_danger_tiles()
        if danger_tiles:
            flicker = (game_time // 300) % 2
            if flicker == 0:
                for col, row in danger_tiles:
                    dx = (col * TILE_SIZE) - camera_x
                    dy = (row * TILE_SIZE) - camera_y
                    
                    # Chỉ vẽ nếu trong viewport
                    if -TILE_SIZE < dx < VIEWPORT_WIDTH and -TILE_SIZE < dy < VIEWPORT_HEIGHT:
                        s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                        s.fill((255, 100, 0, 100))  # Cam
                        self.viewport_area.blit(s, (dx, dy))
                        # Vẽ viền cảnh báo
                        pygame.draw.rect(self.viewport_area, (255, 50, 0), 
                                       (dx, dy, TILE_SIZE, TILE_SIZE), 2)
        
        # 2. Vẽ đường DFS đến mảnh ghép (xanh dương)
        piece_path = path_helper.get_piece_path()
        if piece_path:
            for i, (col, row) in enumerate(piece_path):
                dx = (col * TILE_SIZE) - camera_x
                dy = (row * TILE_SIZE) - camera_y
                
                if -TILE_SIZE < dx < VIEWPORT_WIDTH and -TILE_SIZE < dy < VIEWPORT_HEIGHT:
                    # Hiệu ứng nhấp nháy
                    alpha = 150 + int(50 * ((game_time // 200 + i) % 2))
                    s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                    s.fill((50, 150, 255, alpha))  # Xanh dương
                    self.viewport_area.blit(s, (dx, dy))
                    
                    # Vẽ số thứ tự bước
                    font = pygame.font.SysFont('Segoe UI', 14, bold=True)
                    step_text = font.render(str(i + 1), True, (255, 255, 255))
                    self.viewport_area.blit(step_text, (dx + TILE_SIZE//3, dy + TILE_SIZE//3))
        
        # 3. Vẽ đường BFS thoát hiểm (xanh lá)
        escape_path = path_helper.get_escape_path()
        if escape_path:
            for i, (col, row) in enumerate(escape_path):
                dx = (col * TILE_SIZE) - camera_x
                dy = (row * TILE_SIZE) - camera_y
                
                if -TILE_SIZE < dx < VIEWPORT_WIDTH and -TILE_SIZE < dy < VIEWPORT_HEIGHT:
                    # Hiệu ứng nhấp nháy
                    alpha = 150 + int(50 * ((game_time // 200 + i) % 2))
                    s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                    s.fill((50, 255, 100, alpha))  # Xanh lá
                    self.viewport_area.blit(s, (dx, dy))
                    
                    # Vẽ mũi tên hướng đi
                    font = pygame.font.SysFont('Segoe UI', 14, bold=True)
                    step_text = font.render(str(i + 1), True, (0, 0, 0))
                    self.viewport_area.blit(step_text, (dx + TILE_SIZE//3, dy + TILE_SIZE//3))
