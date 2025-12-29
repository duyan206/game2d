
# settings.py

# --- CẤU HÌNH & HẰNG SỐ ---
TILE_SIZE = 64
MAP_WIDTH = 100
MAP_HEIGHT = 80

# Kích thước giao diện
VIEWPORT_WIDTH = 800
VIEWPORT_HEIGHT = 600
SIDEBAR_WIDTH = 220
TOTAL_SCREEN_WIDTH = SIDEBAR_WIDTH + VIEWPORT_WIDTH + SIDEBAR_WIDTH
TOTAL_SCREEN_HEIGHT = VIEWPORT_HEIGHT
FPS = 60

# --- MÀU SẮC ---
COLOR_BG_SIDEBAR = (30, 30, 40)
COLOR_TEXT_TITLE = (255, 215, 0)
COLOR_TEXT_BODY = (200, 200, 200)
COLOR_BORDER = (100, 100, 120)

# Màu cho Menu
COLOR_MENU_BG = (20, 20, 30)       # Màu nền menu tối
COLOR_BTN_NORMAL = (0, 128, 0)     # Màu nút xanh lá
COLOR_BTN_HOVER = (0, 200, 0)      # Màu nút sáng lên khi di chuột
COLOR_BTN_TEXT = (255, 255, 255)

# Định nghĩa địa hình
TILE_WATER = 0
TILE_SAND = 1
TILE_GRASS = 2
TILE_TREE = 3
TILE_FLOWER = 4
TILE_FIRE = 5
TILE_PIECE = 6   # Mảnh ghép
TILE_BOAT = 7    # Thuyền cứu hộ
TILE_HEALTH = 8  # Hồi HP
TILE_ROCK = 9    # Đá ngầm (chướng ngại vật)
TILE_STAMINA = 10  # Hộp hồi Stamina

COLORS = {
    TILE_WATER: (65, 105, 225),
    TILE_SAND: (238, 214, 175),
    TILE_GRASS: (34, 139, 34),
    TILE_TREE: (139, 69, 19),
    TILE_FLOWER: (255, 105, 180),
    TILE_FIRE: (255, 69, 0),
    TILE_PIECE: (255, 215, 0),   # Vàng gold
    TILE_BOAT: (139, 90, 43),    # Nâu gỗ
    TILE_HEALTH: (0, 255, 100),  # Xanh lá sáng (Health)
    TILE_ROCK: (80, 80, 90),     # Xám đá
    TILE_STAMINA: (0, 200, 255)  # Xanh dương sáng (Stamina)
}

PLAYER_COLOR = (255, 0, 0)

# Fire Settings
FIRE_SPREAD_INTERVAL = 2000  # ms (2 giây lan 1 lần)
FIRE_START_DELAY = 2000      # ms (2 giây sau khi bắt đầu game)

# Rescue Settings
TOTAL_PIECES = 4
FLARE_DELAY = 2000           # ms (2 giây bắn pháo)
BOAT_ARRIVAL_TIME = 10000    # ms (10 giây thuyền đến)
BOARD_BOAT_TIME = 5000       # ms (5 giây để lên thuyền)

# Health Item
TILE_HEALTH = 8
HEALTH_SPAWN_COUNT = 5       # Số lượng vật phẩm hồi máu
HEALTH_RESTORE = 20          # Hồi 20 HP

# Sprint Settings
SPRINT_SPEED = 2             # Tốc độ gấp đôi
SPRINT_STAMINA_COST = 2      # Tiêu hao stamina mỗi bước
STAMINA_REGEN = 0.5          # Hồi stamina mỗi frame

# High Score
HIGH_SCORE_FILE = "highscore.txt"

# Trạng thái Game
GAME_STATE_MENU = 0
GAME_STATE_PLAYING = 1
GAME_STATE_GAMEOVER = 2
GAME_STATE_WIN = 3

# Day/Night Cycle
DAY_DURATION = 200000  # ms (200 giây = 100 ngày + 100 đêm)
MAX_DARKNESS = 180    # Alpha value (0-255), higher is darker

# Minimap
MINIMAP_WIDTH = 150
MINIMAP_HEIGHT = 120
MINIMAP_X = 10  # Vị trí góc trên bên trái
MINIMAP_Y = 10

# Helper Settings (DFS/BFS)
HELPER_STAMINA_COST = 30       # Stamina cần để dùng tìm mảnh ghép (DFS)
HELPER_ESCAPE_HP_THRESHOLD = 50  # HP tối đa để dùng thoát hiểm (BFS)
HELPER_DISPLAY_TIME = 10000    # Thời gian hiển thị đường đi (10 giây)
