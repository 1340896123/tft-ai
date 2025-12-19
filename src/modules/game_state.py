
import re
from src.utils.config import ROI_STAGE, ROI_HP, ROI_TRAITS
from src.core.vision import ScreenCapture, OCRWrapper

class GameStateManager:
    def __init__(self, vision: ScreenCapture, ocr: OCRWrapper):
        self.vision = vision
        self.ocr = ocr

    def get_current_stage(self):
        """
        Returns string like "2-1", "3-5" or empty string if not found.
        """
        img = self.vision.capture_roi(ROI_STAGE)
        text = self.ocr.ocr_text(img)
        # Match pattern d-d
        match = re.search(r'\d-\d', text)
        if match:
            return match.group(0)
        return ""

    def get_self_hp(self):
        """
        Returns int HP.
        """
        img = self.vision.capture_roi(ROI_HP)
        text = self.ocr.ocr_text(img)
        digits = re.sub(r'\D', '', text)
        if digits:
            return int(digits)
        return -1

    def get_traits(self):
        """
        Returns list of active traits (raw text for now).
        """
        img = self.vision.capture_roi(ROI_TRAITS)
        # Detailed OCR might be better here to separate traits
        results = self.ocr.ocr_detailed(img)
        traits = [item['text'] for item in results]
        return traits

    def check_game_over(self):
        """
        Check if game is over (screen matching or specific text).
        TODO: Implement screen matching for "Victory" or "Defeat".
        """
        pass
