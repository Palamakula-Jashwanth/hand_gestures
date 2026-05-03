"""
Virtual Mouse Module
Control mouse cursor with hand gestures
Time Complexity: O(1) per operation
"""

import pyautogui
import numpy as np
from typing import Tuple, Optional
import time

# Configure PyAutoGUI
pyautogui.FAILSAFE = True  # Move to corner to stop
pyautogui.PAUSE = 0.01  # Minimal pause for speed


class VirtualMouse:
    """
    Virtual mouse controller using hand gestures
    Maps hand position to screen coordinates and executes mouse actions
    """
    
    def __init__(self):
        """Initialize virtual mouse"""
        # Get screen size
        self.screen_width, self.screen_height = pyautogui.size()
        
        # Smoothing parameters
        self.smoothing = 0.5  # EMA smoothing factor (0-1)
        self.prev_x = None
        self.prev_y = None
        
        # Click detection
        self.click_threshold = 0.05  # Distance threshold for pinch
        self.last_click_time = 0
        self.click_cooldown = 0.15  # Seconds between clicks (reduced for faster response)
        
        # Drag state
        self.is_dragging = False
        
        # Scroll parameters
        self.scroll_sensitivity = 20
        
        print(f"✓ VirtualMouse initialized (screen: {self.screen_width}x{self.screen_height})")
    
    def move_cursor(self, hand_x: float, hand_y: float) -> None:
        """
        Move cursor based on hand position
        Args:
            hand_x: Normalized hand x position (0-1)
            hand_y: Normalized hand y position (0-1)
        Time Complexity: O(1)
        """
        # Map hand coordinates to screen coordinates
        target_x = int(hand_x * self.screen_width)
        target_y = int(hand_y * self.screen_height)
        
        # Apply smoothing (Exponential Moving Average)
        if self.prev_x is not None and self.prev_y is not None:
            smooth_x = int(self.smoothing * target_x + (1 - self.smoothing) * self.prev_x)
            smooth_y = int(self.smoothing * target_y + (1 - self.smoothing) * self.prev_y)
        else:
            smooth_x = target_x
            smooth_y = target_y
        
        # Update previous position
        self.prev_x = smooth_x
        self.prev_y = smooth_y
        
        # Move cursor
        try:
            pyautogui.moveTo(smooth_x, smooth_y, duration=0)
        except:
            pass  # Ignore errors (e.g., if coordinates are out of bounds)
    
    def left_click(self) -> bool:
        """
        Perform left click with cooldown
        Returns: True if clicked, False if in cooldown
        Time Complexity: O(1)
        """
        current_time = time.time()
        
        # Check cooldown
        if current_time - self.last_click_time < self.click_cooldown:
            return False
        
        try:
            pyautogui.click()
            self.last_click_time = current_time
            print("🖱️ Left Click")
            return True
        except:
            return False
    
    def right_click(self) -> bool:
        """
        Perform right click with cooldown
        Returns: True if clicked, False if in cooldown
        Time Complexity: O(1)
        """
        current_time = time.time()
        
        # Check cooldown
        if current_time - self.last_click_time < self.click_cooldown:
            return False
        
        try:
            pyautogui.rightClick()
            self.last_click_time = current_time
            print("🖱️ Right Click")
            return True
        except:
            return False
    
    def double_click(self) -> bool:
        """
        Perform double click
        Time Complexity: O(1)
        """
        try:
            pyautogui.doubleClick()
            print("🖱️ Double Click")
            return True
        except:
            return False
    
    def start_drag(self) -> None:
        """
        Start dragging (mouse down)
        Time Complexity: O(1)
        """
        if not self.is_dragging:
            try:
                pyautogui.mouseDown()
                self.is_dragging = True
                print("🖱️ Drag Started")
            except:
                pass
    
    def stop_drag(self) -> None:
        """
        Stop dragging (mouse up)
        Time Complexity: O(1)
        """
        if self.is_dragging:
            try:
                pyautogui.mouseUp()
                self.is_dragging = False
                print("🖱️ Drag Stopped")
            except:
                pass
    
    def scroll(self, direction: str, amount: int = None) -> None:
        """
        Scroll up or down
        Args:
            direction: 'up' or 'down'
            amount: Scroll amount (default: scroll_sensitivity)
        Time Complexity: O(1)
        """
        if amount is None:
            amount = self.scroll_sensitivity
        
        try:
            if direction == 'up':
                pyautogui.scroll(amount)
                print(f"🖱️ Scroll Up ({amount})")
            elif direction == 'down':
                pyautogui.scroll(-amount)
                print(f"🖱️ Scroll Down ({amount})")
        except:
            pass
    
    def get_cursor_position(self) -> Tuple[int, int]:
        """
        Get current cursor position
        Returns: (x, y) coordinates
        Time Complexity: O(1)
        """
        return pyautogui.position()
    
    def reset_smoothing(self) -> None:
        """Reset smoothing (for when hand disappears)"""
        self.prev_x = None
        self.prev_y = None
    
    def is_pinch(self, thumb_tip: Tuple[float, float, float], 
                 index_tip: Tuple[float, float, float]) -> bool:
        """
        Detect if thumb and index finger are pinched
        Args:
            thumb_tip: (x, y, z) of thumb tip
            index_tip: (x, y, z) of index tip
        Returns: True if pinched
        Time Complexity: O(1)
        """
        # Calculate distance
        distance = np.sqrt(
            (thumb_tip[0] - index_tip[0])**2 + 
            (thumb_tip[1] - index_tip[1])**2
        )
        
        return distance < self.click_threshold
