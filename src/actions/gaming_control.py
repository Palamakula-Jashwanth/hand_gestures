"""
Gaming Control Module
Control games using hand gestures
Simulates keyboard presses for game control
Time Complexity: O(1) per operation
"""

import pyautogui
import time
from typing import Optional


class GamingControl:
    """
    Gaming controller for gesture-based game control
    Supports multiple games with flexible key mappings
    """
    
    def __init__(self):
        """Initialize gaming controller"""
        # Default key mappings (arrow keys - works for most games)
        self.key_mappings = {
            "UP": ["up", "w", "space"],      # Arrow up, W, or Space
            "DOWN": ["down", "s"],            # Arrow down or S
            "LEFT": ["left", "a"],            # Arrow left or A
            "RIGHT": ["right", "d"],          # Arrow right or D
            "PAUSE": ["esc", "p"],            # ESC or P
            "RESTART": ["r", "enter"]         # R or Enter
        }
        
        # Current active keys (first in list by default)
        self.active_keys = {
            "UP": "up",
            "DOWN": "down",
            "LEFT": "left",
            "RIGHT": "right",
            "PAUSE": "space",      # Changed to Space (more universal)
            "RESTART": "r"
        }
        
        # State tracking
        self.is_paused = False
        self.last_action_time = 0
        self.action_cooldown = 0.15  # Reduced for faster response
        
        # Racing mode state
        self.accelerate_pressed = False
        self.brake_pressed = False
        
        # Game presets
        self.game_presets = {
            "arrow_keys": {"UP": "up", "DOWN": "down", "LEFT": "left", "RIGHT": "right"},
            "wasd": {"UP": "w", "DOWN": "s", "LEFT": "a", "RIGHT": "d"},
            "space_jump": {"UP": "space", "DOWN": "down", "LEFT": "left", "RIGHT": "right"},
            "hill_climb": {"UP": "right", "DOWN": "left", "LEFT": "left", "RIGHT": "right"},  # Hill Climb Racing
        }
        
        print("✓ GamingControl initialized (Flexible mode - supports all games)")
    
    def move_up(self) -> bool:
        """
        Move up / Jump
        Time Complexity: O(1)
        """
        if not self._can_perform_action():
            return False
        
        try:
            pyautogui.press(self.active_keys["UP"])
            self.last_action_time = time.time()
            print(f"🎮 Move UP / Jump ({self.active_keys['UP'].upper()})")
            return True
        except:
            return False
    
    def move_down(self) -> bool:
        """
        Move down / Slide
        Time Complexity: O(1)
        """
        if not self._can_perform_action():
            return False
        
        try:
            pyautogui.press(self.active_keys["DOWN"])
            self.last_action_time = time.time()
            print(f"🎮 Move DOWN / Slide ({self.active_keys['DOWN'].upper()})")
            return True
        except:
            return False
    
    def move_left(self) -> bool:
        """
        Move left
        Time Complexity: O(1)
        """
        if not self._can_perform_action():
            return False
        
        try:
            pyautogui.press(self.active_keys["LEFT"])
            self.last_action_time = time.time()
            print(f"🎮 Move LEFT ({self.active_keys['LEFT'].upper()})")
            return True
        except:
            return False
    
    def move_right(self) -> bool:
        """
        Move right
        Time Complexity: O(1)
        """
        if not self._can_perform_action():
            return False
        
        try:
            pyautogui.press(self.active_keys["RIGHT"])
            self.last_action_time = time.time()
            print(f"🎮 Move RIGHT ({self.active_keys['RIGHT'].upper()})")
            return True
        except:
            return False
    
    def pause_game(self) -> bool:
        """
        Pause game - Press Space
        Time Complexity: O(1)
        """
        try:
            pyautogui.press('space')
            self.is_paused = True
            print(f"⏸️  Game PAUSED (SPACE)")
            return True
        except:
            return False
    
    def resume_game(self) -> bool:
        """
        Resume game - Press Space again
        Time Complexity: O(1)
        """
        try:
            pyautogui.press('space')
            self.is_paused = False
            print(f"▶️  Game RESUMED (SPACE)")
            return True
        except:
            return False
    
    def set_preset(self, preset_name: str) -> bool:
        """
        Set game preset for common control schemes
        Args:
            preset_name: "arrow_keys", "wasd", or "space_jump"
        """
        if preset_name in self.game_presets:
            self.active_keys.update(self.game_presets[preset_name])
            print(f"🎮 Preset set to: {preset_name}")
            print(f"   UP={self.active_keys['UP']}, DOWN={self.active_keys['DOWN']}, "
                  f"LEFT={self.active_keys['LEFT']}, RIGHT={self.active_keys['RIGHT']}")
            return True
        return False
    
    def set_custom_key(self, action: str, key: str) -> bool:
        """
        Set custom key for specific action
        Args:
            action: "UP", "DOWN", "LEFT", "RIGHT", "PAUSE", "RESTART"
            key: Key to press (e.g., "w", "space", "enter")
        """
        if action in self.active_keys:
            self.active_keys[action] = key
            print(f"🎮 {action} key set to: {key.upper()}")
            return True
        return False
    
    def toggle_pause(self) -> bool:
        """
        Toggle pause/resume
        Time Complexity: O(1)
        """
        if self.is_paused:
            return self.resume_game()
        else:
            return self.pause_game()
    
    def hold_accelerate(self) -> bool:
        """
        Hold accelerate key (for racing games) - GAS
        Time Complexity: O(1)
        """
        try:
            pyautogui.keyDown('right')  # Hold right arrow
            self.accelerate_pressed = True
            return True
        except:
            return False
    
    def release_accelerate(self) -> bool:
        """
        Release accelerate key - RELEASE GAS
        Time Complexity: O(1)
        """
        try:
            pyautogui.keyUp('right')  # Release right arrow
            self.accelerate_pressed = False
            return True
        except:
            return False
    
    def hold_brake(self) -> bool:
        """
        Hold brake key (for racing games) - BRAKE
        Time Complexity: O(1)
        """
        try:
            pyautogui.keyDown('left')  # Hold left arrow
            self.brake_pressed = True
            return True
        except:
            return False
    
    def release_brake(self) -> bool:
        """
        Release brake key - RELEASE BRAKE
        Time Complexity: O(1)
        """
        try:
            pyautogui.keyUp('left')  # Release left arrow
            self.brake_pressed = False
            return True
        except:
            return False
    
    def press_gas(self) -> bool:
        """
        Press and hold gas pedal (RIGHT arrow)
        Time Complexity: O(1)
        """
        if not self.accelerate_pressed:
            try:
                pyautogui.keyDown('right')
                self.accelerate_pressed = True
                print("🏎️  GAS PEDAL - Accelerating! (RIGHT arrow held)")
                return True
            except:
                return False
        return False
    
    def release_gas(self) -> bool:
        """
        Release gas pedal
        Time Complexity: O(1)
        """
        if self.accelerate_pressed:
            try:
                pyautogui.keyUp('right')
                self.accelerate_pressed = False
                print("🏎️  Released gas pedal")
                return True
            except:
                return False
        return False
    
    def press_brake(self) -> bool:
        """
        Press and hold brake pedal (LEFT arrow)
        Time Complexity: O(1)
        """
        if not self.brake_pressed:
            try:
                pyautogui.keyDown('left')
                self.brake_pressed = True
                print("🏎️  BRAKE PEDAL - Braking! (LEFT arrow held)")
                return True
            except:
                return False
        return False
    
    def release_brake(self) -> bool:
        """
        Release brake pedal
        Time Complexity: O(1)
        """
        if self.brake_pressed:
            try:
                pyautogui.keyUp('left')
                self.brake_pressed = False
                print("🏎️  Released brake pedal")
                return True
            except:
                return False
        return False
    
    def release_all_keys(self) -> None:
        """
        Release all held keys (cleanup)
        Time Complexity: O(1)
        """
        if self.accelerate_pressed:
            self.release_accelerate()
        if self.brake_pressed:
            self.release_brake()
    
    def jump(self) -> bool:
        """
        Jump (space bar for many games)
        Time Complexity: O(1)
        """
        if not self._can_perform_action():
            return False
        
        try:
            pyautogui.press('space')
            self.last_action_time = time.time()
            print("🎮 JUMP")
            return True
        except:
            return False
    
    def set_game_type(self, game_type: str) -> None:
        """
        Set game type for specific key mappings
        Args:
            game_type: "subway_surfers", "temple_run", "flappy_bird", "chrome_dino", "hill_climb", etc.
        """
        if game_type == "flappy_bird" or game_type == "chrome_dino":
            self.set_custom_key("UP", "space")
            print(f"🎮 Game type set to: {game_type} (Space to jump)")
        elif game_type in ["subway_surfers", "temple_run"]:
            self.set_preset("arrow_keys")
            print(f"🎮 Game type set to: {game_type} (Arrow keys)")
        elif game_type == "hill_climb" or game_type == "hill_climb_racing":
            self.set_preset("hill_climb")
            print(f"🎮 Game type set to: Hill Climb Racing")
            print(f"   Swipe RIGHT = Accelerate (gas)")
            print(f"   Swipe LEFT = Brake/Reverse")
        elif game_type == "wasd_game":
            self.set_preset("wasd")
            print(f"🎮 Game type set to: {game_type} (WASD keys)")
        else:
            print(f"🎮 Game type set to: {game_type} (Default arrow keys)")
    
    def _can_perform_action(self) -> bool:
        """
        Check if enough time has passed since last action (cooldown)
        Time Complexity: O(1)
        """
        current_time = time.time()
        return (current_time - self.last_action_time) >= self.action_cooldown
    
    def get_status(self) -> dict:
        """
        Get current gaming status
        Time Complexity: O(1)
        """
        return {
            "is_paused": self.is_paused,
            "active_keys": self.active_keys,
            "key_mappings": self.key_mappings
        }
