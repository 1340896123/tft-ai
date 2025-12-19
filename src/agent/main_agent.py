
import time
import json
from src.core.vision import ScreenCapture, OCRWrapper
from src.core.input import InputManager
from src.modules.economy import EconomyManager
from src.modules.game_state import GameStateManager
from src.modules.board import BoardManager
from src.modules.special import SpecialMechanics
from src.utils.config import SCREENSHOT_INTERVAL

class TFTAgent:
    def __init__(self):
        print("Initializing TFT Agent...")
        # Initialize Core
        self.vision = ScreenCapture()
        self.ocr = OCRWrapper()
        self.input_mgr = InputManager()

        # Initialize Modules
        self.economy = EconomyManager(self.vision, self.ocr, self.input_mgr)
        self.game_state = GameStateManager(self.vision, self.ocr)
        self.board = BoardManager(self.vision, self.ocr)
        self.special = SpecialMechanics(self.vision, self.ocr, self.input_mgr)
        print("Initialization Complete.")

    def get_full_state(self):
        """
        Aggregates all state info into a dict.
        """
        state = {
            "timestamp": time.time(),
            "gold": self.economy.get_gold(),
            "interest": self.economy.get_interest_level(),
            "shop_cards": self.economy.scan_shop(),
            "stage": self.game_state.get_current_stage(),
            "hp": self.game_state.get_self_hp(),
            "traits": self.game_state.get_traits(),
            "board_units": self.board.scan_board(),
            "bench_units": self.board.scan_bench(),
            "inventory": self.board.scan_inventory(),
            "augments": self.special.identify_augments()
        }
        return state

    def run(self):
        print("TFT Agent Started. Press Ctrl+C to stop.")
        try:
            while True:
                start_time = time.time()
                state = self.get_full_state()
                
                # Print state for verification (in real usage, this goes to LLM)
                print(f"State at {state['timestamp']}: Stage={state['stage']}, Gold={state['gold']}, HP={state['hp']}")
                # print(json.dumps(state, indent=2))

                # Sleep needed to adhere to interval
                elapsed = time.time() - start_time
                sleep_time = max(0, SCREENSHOT_INTERVAL - elapsed)
                time.sleep(sleep_time)

        except KeyboardInterrupt:
            print("Agent Stopped.")
