
import re
from src.utils.config import ROI_GOLD, ROI_SHOP
from src.core.vision import ScreenCapture, OCRWrapper
from src.core.input import InputManager

class EconomyManager:
    def __init__(self, vision: ScreenCapture, ocr: OCRWrapper, input_mgr: InputManager):
        self.vision = vision
        self.ocr = ocr
        self.input = input_mgr

    def get_gold(self):
        """
        Captures gold area and OCRs the number.
        Returns int or -1 if failed.
        """
        img = self.vision.capture_roi(ROI_GOLD)
        text = self.ocr.ocr_text(img)
        # Clean text: remove non-digit characters
        digits = re.sub(r'\D', '', text)
        if digits:
            return int(digits)
        return -1

    def scan_shop(self):
        """
        Captures shop area, OCRs card names.
        Returns a list of 5 strings (names). Empty string if slot is empty/unknown.
        """
        img = self.vision.capture_roi(ROI_SHOP)
        # Detailed OCR to get positions
        results = self.ocr.ocr_detailed(img)
        
        # We need to map these results to 5 slots.
        # Shop width is ROI_SHOP[2]. Divided by 5.
        shop_width = ROI_SHOP[2]
        slot_width = shop_width / 5
        
        slots = [""] * 5
        
        for item in results:
            text = item['text']
            box = item['box']
            # box is [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
            # use center x to determine slot
            center_x = (box[0][0] + box[1][0]) / 2
            
            slot_index = int(center_x // slot_width)
            if 0 <= slot_index < 5:
                # Append text if multiple lines are detected in same slot (e.g. long names)
                if slots[slot_index]:
                    slots[slot_index] += " " + text
                else:
                    slots[slot_index] = text
        
        return slots

    def buy_card_by_name(self, card_name):
        """
        Scans shop, finds card_name (partial match), buys it.
        Returns True if bought.
        """
        current_shop = self.scan_shop()
        for i, name in enumerate(current_shop):
            if card_name.lower() in name.lower():
                self.input.buy_card(i)
                return True
        return False

    def refresh(self):
        self.input.refresh_shop()

    def buy_xp(self):
        self.input.buy_xp()

    def get_interest_level(self):
        """
        Calculates interest based on gold or orb detection.
        For now, simple calculation based on gold.
        """
        gold = self.get_gold()
        if gold < 0:
            return 0
        interest = min(gold // 10, 5)
        return interest
