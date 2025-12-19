
from src.utils.config import ROI_BOARD, ROI_BENCH, ROI_INVENTORY
from src.core.vision import ScreenCapture, OCRWrapper

class BoardManager:
    def __init__(self, vision: ScreenCapture, ocr: OCRWrapper):
        self.vision = vision
        self.ocr = ocr

    def scan_board(self):
        """
        Scans board for champions.
        Returns list of dicts: {'name': str, 'pos': (x, y)}
        NOTE: Without object detection, this relies on OCRing text (names) above headers.
        """
        img = self.vision.capture_roi(ROI_BOARD)
        # Detailed OCR
        results = self.ocr.ocr_detailed(img)
        
        # Mapped to board relative coordinates
        units = []
        for item in results:
            # item = {'text': ..., 'confidence': ..., 'box': ...}
            # Adjust box to absolute screen coordinates if needed, but here relative to ROI
            units.append({
                'name': item['text'],
                'box': item['box'] # Relative to ROI_BOARD
            })
        return units

    def scan_bench(self):
        """
        Scans bench for champions.
        """
        img = self.vision.capture_roi(ROI_BENCH)
        results = self.ocr.ocr_detailed(img)
        bench_units = [item['text'] for item in results]
        return bench_units

    def scan_inventory(self):
        """
        Scans inventory for items.
        """
        img = self.vision.capture_roi(ROI_INVENTORY)
        results = self.ocr.ocr_detailed(img)
        items = [item['text'] for item in results]
        return items
