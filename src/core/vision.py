
import cv2
import numpy as np
import mss
from paddleocr import PaddleOCR
from src.utils.config import SCREENSHOT_INTERVAL

class ScreenCapture:
    def __init__(self):
        self.sct = mss.mss()
    
    def capture_screen(self, monitor_index=1):
        """Captures the full screen of the specified monitor."""
        monitor = self.sct.monitors[monitor_index]
        sct_img = self.sct.grab(monitor)
        # Convert to numpy array (BGRA) -> BGR for OpenCV
        img = np.array(sct_img)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img

    def capture_roi(self, roi):
        """
        Captures a Region of Interest.
        roi: tuple (x, y, w, h)
        """
        x, y, w, h = roi
        # MSS grab expects dict: {'top': y, 'left': x, 'width': w, 'height': h}
        monitor = {'top': int(y), 'left': int(x), 'width': int(w), 'height': int(h)}
        sct_img = self.sct.grab(monitor)
        img = np.array(sct_img)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img

class OCRWrapper:
    def __init__(self, lang='en'):
        # use_angle_cls=True helps with rotated text, but slightly slower
        # lang could be 'ch' for Chinese server
        self.ocr = PaddleOCR(use_angle_cls=False, lang=lang, show_log=False)

    def ocr_text(self, image):
        """
        Returns the concatenated text found in the image.
        image: OpenCV numpy array
        """
        result = self.ocr.ocr(image, cls=False)
        if not result or result[0] is None:
            return ""
        
        # result structure: [[[[x1,y1],...], ("text", conf)], ...]
        text_list = [line[1][0] for line in result[0]]
        return " ".join(text_list)

    def ocr_detailed(self, image):
        """
        Returns list of dicts: {'text': str, 'confidence': float, 'box': list}
        """
        result = self.ocr.ocr(image, cls=False)
        output = []
        if not result or result[0] is None:
            return output
            
        for line in result[0]:
            box = line[0]
            text = line[1][0]
            conf = line[1][1]
            output.append({
                'text': text,
                'confidence': conf,
                'box': box
            })
        return output

class TemplateMatcher:
    def match_template(self, screen_img, template_path, threshold=0.8):
        """
        Finds template in screen_img.
        Returns (x, y) center coordinates or None if not found.
        """
        template = cv2.imread(template_path, cv2.IMREAD_COLOR)
        if template is None:
            print(f"Error: Template not found at {template_path}")
            return None

        result = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            # max_loc is top-left corner
            t_h, t_w = template.shape[:2]
            center_x = max_loc[0] + t_w // 2
            center_y = max_loc[1] + t_h // 2
            return (center_x, center_y)
        return None
