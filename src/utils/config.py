
"""
Configuration file for TFT AI Agent.
Defines screen resolution, ROI (Region of Interest) coordinates, and other constants.
"""

# Default Target Resolution (The bot assumes the game is running at this resolution)
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080

# ROI Definitions (x, y, w, h) - Based on 1920x1080
# You may need to adjust these based on actual game screenshots.

# Economy
ROI_GOLD = (870, 880, 100, 40) # Approximate location of gold count
ROI_SHOP = (480, 920, 960, 160) # The 5 cards area

# Game State
ROI_STAGE = (750, 0, 100, 40) # Top center stage indicator (e.g., 2-1)
ROI_HP = (1760, 930, 80, 40) # Bottom right HP (approx)
ROI_TRAITS = (10, 200, 100, 600) # Left side traits panel
ROI_BOARD = (480, 200, 1000, 500) # Grid area
ROI_BENCH = (400, 750, 1100, 100) # Bench area
ROI_INVENTORY = (20, 700, 100, 300) # Item area
ROI_AUGMENTS = (300, 400, 1320, 300) # Augment selection area

# System
SCREENSHOT_INTERVAL = 0.5 # Seconds between sensing ticks
ocr_lang = 'en' # 'en' or 'ch', depending on game language
