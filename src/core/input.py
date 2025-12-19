
import pydirectinput
import time
from src.utils.config import ROI_SHOP

class InputManager:
    def __init__(self):
        pydirectinput.PAUSE = 0.05 # Add small delay between actions

    def click(self, x, y):
        """Moves mouse to (x, y) and clicks."""
        pydirectinput.moveTo(int(x), int(y))
        pydirectinput.click()

    def right_click(self, x, y):
        """Moves mouse to (x, y) and right clicks (Movement)."""
        pydirectinput.moveTo(int(x), int(y))
        pydirectinput.rightClick()

    def press_key(self, key):
        """Presses a keyboard key (e.g., 'd', 'f')."""
        pydirectinput.press(key)

    def buy_xp(self):
        """Buys experience (default hotkey 'f')."""
        self.press_key('f')

    def refresh_shop(self):
        """Refreshes shop (default hotkey 'd')."""
        self.press_key('d')

    def buy_card(self, slot_index):
        """
        Buys card at specific slot index (0-4).
        Calculates position based on ROI_SHOP.
        """
        if not (0 <= slot_index <= 4):
            print(f"Invalid slot index: {slot_index}")
            return

        shop_x, shop_y, shop_w, shop_h = ROI_SHOP
        card_width = shop_w / 5
        
        # Calculate center of the card
        center_x = shop_x + (slot_index * card_width) + (card_width / 2)
        center_y = shop_y + (shop_h / 2)

        self.click(center_x, center_y)

    def move_to_center(self):
        """Click center of screen (e.g. to move champion)."""
        # Assuming 1920x1080
        pydirectinput.moveTo(960, 540)
        pydirectinput.rightClick() 
