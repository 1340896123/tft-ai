
TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_full_state",
            "description": "Get the current full state of the game including gold, hp, shop, board, etc.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "scan_shop",
            "description": "Scan the current shop for available champion cards.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buy_card",
            "description": "Buy a champion from the shop by slot index (0-4).",
            "parameters": {
                "type": "object",
                "properties": {
                    "slot_index": {
                        "type": "integer",
                        "description": "The index of the card to buy (0-4)."
                    }
                },
                "required": ["slot_index"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "refresh_shop",
            "description": "Refresh the shop (reroll) costing 2 gold.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buy_xp",
            "description": "Buy experience points costing 4 gold.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "select_augment",
            "description": "Select an augment by index (0-2).",
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {
                        "type": "integer",
                        "description": "Index of the augment to select (0-2)."
                    }
                },
                "required": ["index"]
            }
        }
    }
]
