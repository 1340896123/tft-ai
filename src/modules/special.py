
from src.utils.config import ROI_AUGMENTS
from src.core.vision import ScreenCapture, OCRWrapper
from src.core.input import InputManager

class SpecialMechanics:
    def __init__(self, vision: ScreenCapture, ocr: OCRWrapper, input_mgr: InputManager):
        self.vision = vision
        self.ocr = ocr
        self.input = input_mgr

    def identify_augments(self):
        """
        Returns list of text strings found in augment area.
        TODO: Improve logic to group text into 3 distinct augments.
        """
        img = self.vision.capture_roi(ROI_AUGMENTS)
        results = self.ocr.ocr_detailed(img)
        # Return raw text for now
        return [item['text'] for item in results]

    def select_augment(self, index):
        """
        Selects augment at index 0, 1, or 2.
        """
        if not (0 <= index <= 2):
            return

        x, y, w, h = ROI_AUGMENTS
        slot_width = w / 3
        
        # Calculate center of the slot
        center_x = x + (index * slot_width) + (slot_width / 2)
        center_y = y + (h / 2)
        
        self.input.click(center_x, center_y)

    def move_to_carousel(self):
        """
        Simple logic to move towards the center of the screen (Carousel usually happens in center).
        """
        # Center of screen 1920x1080
        target_x = 1920 / 2
        target_y = 1080 / 2
        self.input.right_click(target_x, target_y)
