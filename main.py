import pygame
import sys
import io

# Fix encoding issue on Windows console
sys.stdout.reconfigure(encoding='utf-8')

from settings import *
from utils import load_assets
from world import generate_island_map
from player import Player
from ui import UI
from fire import FireSystem
from rescue import RescueSystem
from score import load_high_score, save_high_score, format_time
from helper import PathHelper

def main():
    pygame.init()
    
    # Fonts - Sử dụng Segoe UI để hỗ trợ tiếng Việt tốt hơn
    font_title = pygame.font.SysFont('Segoe UI', 32, bold=True)
    font_body = pygame.font.SysFont('Segoe UI', 20)
    font_menu = pygame.font.SysFont('Segoe UI', 50, bold=True)
    
    # Setup Screen
    screen_total = pygame.display.set_mode((TOTAL_SCREEN_WIDTH, TOTAL_SCREEN_HEIGHT))
    pygame.display.set_caption("Game Sinh Tồn 2D")
    clock = pygame.time.Clock()
    
    # High Score
    high_score = load_high_score()
    
    # Init Objects
    game_assets = load_assets()
    map_data = generate_island_map(MAP_WIDTH, MAP_HEIGHT)
    ui_manager = UI(screen_total)
    
    # Setup Player Position
    start_x, start_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
    # Tìm điểm spawn hợp lệ
    while map_data[start_y][start_x] in [TILE_WATER, TILE_TREE]:
        start_x += 1
        start_y += (start_x % 2)
        
    player = Player(start_x, start_y)
    
    # Game State
    current_state = GAME_STATE_MENU
    game_log = ["- Sẵn sàng...", "- Bấm nút để chơi."]
    
    # Fire System
    fire_system = FireSystem()
    last_damage_time = 0
    
    # Rescue System
    rescue_system = RescueSystem()
    rescue_system.place_pieces(map_data)
    
    # Path Helper System (DFS/BFS)
    path_helper = PathHelper()
    
    # Survival Timer
    game_start_time = 0
    survival_time = 0
    
    # Camera
    camera_x = 0
    camera_y = 0
    
    # Menu Button
    btn_width, btn_height = 200, 80
    btn_x = (TOTAL_SCREEN_WIDTH // 2) - (btn_width // 2)
    btn_y = (TOTAL_SCREEN_HEIGHT // 2) - (btn_height // 2)
    start_button_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
    
    # Game Over Buttons
    retry_btn = pygame.Rect(btn_x - 110, btn_y + 100, btn_width, 60)
    home_btn = pygame.Rect(btn_x + 110, btn_y + 100, btn_width, 60)

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        
        # --- INPUT HANDLER ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if current_state == GAME_STATE_MENU:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if start_button_rect.collidepoint(mouse_pos):
                            print("Bắt đầu game!")
                            game_start_time = pygame.time.get_ticks()
                            current_state = GAME_STATE_PLAYING
            
            elif current_state == GAME_STATE_PLAYING:
                # Kiểm tra player có bị đóng băng không (đang bắn pháo)
                if not rescue_system.is_player_frozen(pygame.time.get_ticks()):
                    if event.type == pygame.KEYDOWN:
                        dx, dy = 0, 0
                        if event.key == pygame.K_LEFT or event.key == pygame.K_a: dx = -1
                        elif event.key == pygame.K_RIGHT or event.key == pygame.K_d: dx = 1
                        elif event.key == pygame.K_UP or event.key == pygame.K_w: dy = -1
                        elif event.key == pygame.K_DOWN or event.key == pygame.K_s: dy = 1
                        
                        # Xử lý di chuyển
                        if dx != 0 or dy != 0:
                            # Kiểm tra giữ Shift để sprint
                            keys = pygame.key.get_pressed()
                            sprint = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
                            player.move(dx, dy, map_data, game_log, sprint)
                        
                        # Phím H: BFS tìm mảnh ghép
                        if event.key == pygame.K_h:
                            path_helper.activate_piece_finder(
                                player, map_data, rescue_system.piece_positions,
                                pygame.time.get_ticks(), game_log
                            )
                        
                        # Phím E: BFS thoát hiểm
                        if event.key == pygame.K_e:
                            path_helper.activate_escape_finder(
                                player, map_data, fire_system.fire_tiles,
                                pygame.time.get_ticks(), game_log
                            )
                
                        # Phím Enter: Lên thuyền
                        if event.key == pygame.K_RETURN:
                            if rescue_system.can_board:
                                if rescue_system.board_boat():
                                    if survival_time > high_score:
                                        high_score = survival_time
                                        save_high_score(high_score)
                                    current_state = GAME_STATE_WIN
                
                # Nút lên thuyền (chuột)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if rescue_system.can_board:
                            if rescue_system.board_boat():
                                # Lưu high score khi thắng
                                if survival_time > high_score:
                                    high_score = survival_time
                                    save_high_score(high_score)
                                current_state = GAME_STATE_WIN
            
            elif current_state == GAME_STATE_GAMEOVER:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if retry_btn.collidepoint(mouse_pos):
                            # Reset game
                            map_data = generate_island_map(MAP_WIDTH, MAP_HEIGHT)
                            start_x, start_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
                            while map_data[start_y][start_x] in [TILE_WATER, TILE_TREE]:
                                start_x += 1
                                start_y += (start_x % 2)
                            player = Player(start_x, start_y)
                            fire_system = FireSystem()
                            rescue_system = RescueSystem()
                            rescue_system.place_pieces(map_data)
                            game_log = ["- Chơi lại!", "- Hãy sống sót."]
                            current_state = GAME_STATE_PLAYING
                        elif home_btn.collidepoint(mouse_pos):
                            # Về trang chủ
                            map_data = generate_island_map(MAP_WIDTH, MAP_HEIGHT)
                            start_x, start_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
                            while map_data[start_y][start_x] in [TILE_WATER, TILE_TREE]:
                                start_x += 1
                                start_y += (start_x % 2)
                            player = Player(start_x, start_y)
                            fire_system = FireSystem()
                            rescue_system = RescueSystem()
                            rescue_system.place_pieces(map_data)
                            game_log = ["- Sẵn sàng...", "- Bấm nút để chơi."]
                            current_state = GAME_STATE_MENU
            
            elif current_state == GAME_STATE_WIN:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if retry_btn.collidepoint(mouse_pos):
                            # Reset game
                            map_data = generate_island_map(MAP_WIDTH, MAP_HEIGHT)
                            start_x, start_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
                            while map_data[start_y][start_x] in [TILE_WATER, TILE_TREE]:
                                start_x += 1
                                start_y += (start_x % 2)
                            player = Player(start_x, start_y)
                            fire_system = FireSystem()
                            rescue_system = RescueSystem()
                            rescue_system.place_pieces(map_data)
                            game_log = ["- Chơi lại!", "- Hãy sống sót."]
                            current_state = GAME_STATE_PLAYING
                        elif home_btn.collidepoint(mouse_pos):
                            # Về trang chủ
                            map_data = generate_island_map(MAP_WIDTH, MAP_HEIGHT)
                            start_x, start_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
                            while map_data[start_y][start_x] in [TILE_WATER, TILE_TREE]:
                                start_x += 1
                                start_y += (start_x % 2)
                            player = Player(start_x, start_y)
                            fire_system = FireSystem()
                            rescue_system = RescueSystem()
                            rescue_system.place_pieces(map_data)
                            game_log = ["- Sẵn sàng...", "- Bấm nút để chơi."]
                            current_state = GAME_STATE_MENU

        # --- UPDATE & RENDER ---
        if current_state == GAME_STATE_MENU:
            ui_manager.draw_menu(font_menu, font_body, font_title, start_button_rect, mouse_pos, high_score)
            
        elif current_state == GAME_STATE_PLAYING:
            player.update()
            
            # Camera Update (Target pixel position for smoothness)
            target_cam_x = player.pixel_x - (VIEWPORT_WIDTH // 2) + (TILE_SIZE // 2)
            target_cam_y = player.pixel_y - (VIEWPORT_HEIGHT // 2) + (TILE_SIZE // 2)
            
            camera_x += (target_cam_x - camera_x) * 0.1
            camera_y += (target_cam_y - camera_y) * 0.1
            
            # Kẹp camera
            max_cam_x = (MAP_WIDTH * TILE_SIZE) - VIEWPORT_WIDTH
            max_cam_y = (MAP_HEIGHT * TILE_SIZE) - VIEWPORT_HEIGHT
            camera_x = max(0, min(camera_x, max_cam_x))
            camera_y = max(0, min(camera_y, max_cam_y))
            
            game_time = pygame.time.get_ticks()
            survival_time = game_time - game_start_time
            
            # Fire System Update
            fire_system.update(map_data, game_time)
            
            # Rescue System Update
            if rescue_system.check_piece_pickup(player, map_data, game_log):
                # Đủ 4 mảnh - kích hoạt pháo
                rescue_system.activate_flare(game_time, game_log)
            
            rescue_system.update(game_time, map_data, game_log)
            rescue_system.check_near_boat(player, game_time)
            
            # Helper System Update
            path_helper.update(game_time, fire_system.fire_tiles, map_data, (player.grid_x, player.grid_y))
            
            # Check player fire damage (5 HP per second)
            if fire_system.check_player_damage(player, game_time):
                if game_time - last_damage_time >= 1000:  # 1 giây
                    player.stats["HP"] -= 5
                    last_damage_time = game_time
                    game_log.append("🔥 Bạn đang bị cháy! -5 HP")
                    if len(game_log) > 10:
                        game_log.pop(0)
                    if player.stats["HP"] <= 0:
                        player.stats["HP"] = 0
                        # Lưu high score
                        if survival_time > high_score:
                            high_score = survival_time
                            save_high_score(high_score)
                        current_state = GAME_STATE_GAMEOVER
            
            ui_manager.draw_game_screen(
                player, map_data, camera_x, camera_y, 
                game_assets, game_log, (font_title, font_body), game_time
            )
            
            # Vẽ đường đi helper (DFS/BFS)
            ui_manager.draw_helper_paths(
                path_helper, camera_x, camera_y, game_time
            )
            
            ui_manager.draw_minimap(map_data, player)
            
            # Vẽ icon thuyền trên minimap nếu thuyền đã đến
            if rescue_system.boat_arrived:
                ui_manager.draw_boat_on_minimap(rescue_system.boat_position)
            
            # Vẽ UI cứu hộ và thời gian sống sót
            ui_manager.draw_rescue_ui(rescue_system, font_title, font_body, mouse_pos, game_time)
            ui_manager.draw_survival_time(survival_time, high_score, font_body)
        
        elif current_state == GAME_STATE_GAMEOVER:
            # Vẽ game screen phía sau (tối mờ)
            ui_manager.draw_game_screen(
                player, map_data, camera_x, camera_y, 
                game_assets, game_log, (font_title, font_body), pygame.time.get_ticks()
            )
            ui_manager.draw_game_over(font_menu, font_title, retry_btn, home_btn, mouse_pos)
        
        elif current_state == GAME_STATE_WIN:
            ui_manager.draw_game_screen(
                player, map_data, camera_x, camera_y, 
                game_assets, game_log, (font_title, font_body), pygame.time.get_ticks()
            )
            is_new_record = survival_time >= high_score and survival_time > 0
            ui_manager.draw_win_screen(font_menu, font_title, retry_btn, home_btn, mouse_pos, survival_time, high_score, is_new_record)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
