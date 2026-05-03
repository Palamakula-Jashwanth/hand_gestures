"""
Advanced Gesture Recognition Module
Supports two-hand gestures and gaming controls
Time Complexity: O(n) where n = number of hands
"""

import numpy as np
from typing import List, Tuple, Optional, Dict
from src.detection.hand_detector import HandLandmarks
from config import LANDMARK_INDICES


class AdvancedGestureRecognizer:
    """
    Advanced gesture recognition supporting:
    - Two-hand gestures
    - Swipe detection for gaming
    - Mode switching
    - Complex gesture combinations
    """
    
    def __init__(self):
        """Initialize advanced gesture recognizer"""
        # Swipe detection parameters
        self.swipe_threshold = 0.10  # Reduced threshold for easier swipe detection
        self.swipe_history = []
        self.max_history = 8  # Reduced for faster response
        
        # Mode switching
        self.both_palms_open_count = 0
        self.mode_switch_threshold = 10  # Frames to confirm mode switch
        
        # Double click detection
        self.both_pointing_count = 0
        self.double_click_threshold = 5  # Reduced for faster response
        
        print("✓ AdvancedGestureRecognizer initialized")
    
    def detect_both_palms_open(self, hands_data: List[HandLandmarks]) -> bool:
        """
        Detect if both hands show open palms (mode switch gesture)
        Args:
            hands_data: List of detected hands
        Returns:
            True if both palms are open
        Time Complexity: O(n) where n = number of hands
        """
        if len(hands_data) != 2:
            self.both_palms_open_count = 0
            return False
        
        # Check if both hands have all fingers extended
        both_open = True
        for hand_data in hands_data:
            finger_states = self._get_finger_states(hand_data)
            if sum(finger_states) != 5:  # Not all fingers extended
                both_open = False
                break
        
        if both_open:
            self.both_palms_open_count += 1
            if self.both_palms_open_count >= self.mode_switch_threshold:
                self.both_palms_open_count = 0
                return True
        else:
            self.both_palms_open_count = 0
        
        return False
    
    def detect_both_pointing(self, hands_data: List[HandLandmarks]) -> bool:
        """
        Detect if both hands are pointing (double click gesture)
        Args:
            hands_data: List of detected hands
        Returns:
            True if both hands pointing
        Time Complexity: O(n)
        """
        if len(hands_data) != 2:
            self.both_pointing_count = 0
            return False
        
        # Check if both hands have only index finger extended
        both_pointing = True
        for hand_data in hands_data:
            finger_states = self._get_finger_states(hand_data)
            # Only index finger (finger_states[1]) should be extended
            if not (finger_states[1] == 1 and sum(finger_states) == 1):
                both_pointing = False
                break
        
        if both_pointing:
            self.both_pointing_count += 1
            if self.both_pointing_count >= self.double_click_threshold:
                self.both_pointing_count = 0
                return True
        else:
            self.both_pointing_count = 0
        
        return False
    
    def detect_both_fists(self, hands_data: List[HandLandmarks]) -> bool:
        """
        Detect if both hands are closed (fists) - for double click
        Args:
            hands_data: List of detected hands
        Returns:
            True if both hands are fists
        Time Complexity: O(n)
        """
        if len(hands_data) != 2:
            return False
        
        # Check if both hands have all fingers closed
        both_closed = True
        for hand_data in hands_data:
            finger_states = self._get_finger_states(hand_data)
            # All fingers should be closed (sum should be 0)
            if sum(finger_states) > 0:
                both_closed = False
                break
        
        return both_closed
    
    def detect_right_fist(self, hand_data: HandLandmarks) -> bool:
        """
        Detect if right hand is closed (fist) - for right click
        Args:
            hand_data: Hand landmarks
        Returns:
            True if hand is fist
        Time Complexity: O(1)
        """
        if hand_data.handedness != "Right":
            return False
        
        finger_states = self._get_finger_states(hand_data)
        # All fingers should be closed (sum should be 0)
        return sum(finger_states) == 0
    
    def detect_swipe_direction(self, hand_data: HandLandmarks) -> Optional[str]:
        """
        Detect swipe direction for gaming (UP, DOWN, LEFT, RIGHT)
        Args:
            hand_data: Hand landmarks
        Returns:
            Direction string or None
        Time Complexity: O(1)
        """
        # Get index fingertip position
        try:
            index_tip = hand_data.get_landmark_by_name("INDEX_FINGER_TIP")
            
            # Add to history
            self.swipe_history.append((index_tip[0], index_tip[1]))
            if len(self.swipe_history) > self.max_history:
                self.swipe_history.pop(0)
            
            # Need at least 3 frames to detect swipe (reduced for faster response)
            if len(self.swipe_history) < 3:
                return None
            
            # Calculate movement
            start_pos = self.swipe_history[0]
            end_pos = self.swipe_history[-1]
            
            dx = end_pos[0] - start_pos[0]
            dy = end_pos[1] - start_pos[1]
            
            # Check if movement is significant
            if abs(dx) < self.swipe_threshold and abs(dy) < self.swipe_threshold:
                return None
            
            # Determine primary direction
            if abs(dx) > abs(dy):
                # Horizontal swipe
                if dx > 0:
                    self.swipe_history.clear()
                    return "RIGHT"
                else:
                    self.swipe_history.clear()
                    return "LEFT"
            else:
                # Vertical swipe
                if dy > 0:
                    self.swipe_history.clear()
                    return "DOWN"
                else:
                    self.swipe_history.clear()
                    return "UP"
        
        except:
            return None
    
    def detect_pinch(self, hand_data: HandLandmarks) -> bool:
        """
        Detect pinch gesture (thumb + index close together)
        Args:
            hand_data: Hand landmarks
        Returns:
            True if pinched
        Time Complexity: O(1)
        """
        try:
            thumb_tip = hand_data.get_landmark_by_name("THUMB_TIP")
            index_tip = hand_data.get_landmark_by_name("INDEX_FINGER_TIP")
            
            # Calculate distance
            distance = np.sqrt(
                (thumb_tip[0] - index_tip[0])**2 + 
                (thumb_tip[1] - index_tip[1])**2
            )
            
            return distance < 0.08  # Threshold for pinch (increased for easier detection)
        except:
            return False
    
    def detect_palm_open_close(self, hand_data: HandLandmarks) -> str:
        """
        Detect if palm is open or closed
        Args:
            hand_data: Hand landmarks
        Returns:
            "OPEN" or "CLOSED" or "PARTIAL"
        Time Complexity: O(1)
        """
        finger_states = self._get_finger_states(hand_data)
        num_extended = sum(finger_states)
        
        # Stricter thresholds for better fist detection
        if num_extended >= 4:  # 4 or more fingers = OPEN
            return "OPEN"
        elif num_extended == 0:  # All fingers closed = CLOSED (complete fist)
            return "CLOSED"
        else:
            return "PARTIAL"
    
    def is_fist(self, hand_data: HandLandmarks) -> bool:
        """
        Simple fist detection - all fingers must be closed
        Args:
            hand_data: Hand landmarks
        Returns:
            True if hand is a complete fist (all fingers closed)
        Time Complexity: O(1)
        """
        finger_states = self._get_finger_states(hand_data)
        num_extended = sum(finger_states)
        
        # Complete fist = 0 fingers extended
        return num_extended == 0
    
    def is_palm_open(self, hand_data: HandLandmarks) -> bool:
        """
        Simple palm open detection - most fingers must be extended
        Args:
            hand_data: Hand landmarks
        Returns:
            True if palm is open (4+ fingers extended)
        Time Complexity: O(1)
        """
        finger_states = self._get_finger_states(hand_data)
        num_extended = sum(finger_states)
        
        # Palm open = 4 or more fingers extended
        return num_extended >= 4
    
    def _get_finger_states(self, hand_data: HandLandmarks) -> List[int]:
        """
        Get finger states (extended=1, folded=0)
        Returns: [thumb, index, middle, ring, pinky]
        Time Complexity: O(1)
        """
        landmarks = hand_data.landmarks
        finger_states = []
        
        # Thumb (check x-coordinate)
        thumb_tip = landmarks[LANDMARK_INDICES["THUMB_TIP"]]
        thumb_ip = landmarks[LANDMARK_INDICES["THUMB_IP"]]
        
        if hand_data.handedness == "Right":
            thumb_extended = thumb_tip[0] < thumb_ip[0]
        else:
            thumb_extended = thumb_tip[0] > thumb_ip[0]
        
        finger_states.append(1 if thumb_extended else 0)
        
        # Other fingers (check y-coordinate)
        finger_names = ["INDEX_FINGER", "MIDDLE_FINGER", "RING_FINGER", "PINKY"]
        
        for finger_name in finger_names:
            tip_idx = LANDMARK_INDICES[f"{finger_name}_TIP"]
            pip_idx = LANDMARK_INDICES[f"{finger_name}_PIP"]
            
            tip_y = landmarks[tip_idx][1]
            pip_y = landmarks[pip_idx][1]
            
            # Extended if tip is above PIP joint
            extended = tip_y < pip_y
            finger_states.append(1 if extended else 0)
        
        return finger_states
    
    def get_right_hand(self, hands_data: List[HandLandmarks]) -> Optional[HandLandmarks]:
        """Get right hand from detected hands"""
        for hand in hands_data:
            if hand.handedness == "Right":
                return hand
        return None
    
    def get_left_hand(self, hands_data: List[HandLandmarks]) -> Optional[HandLandmarks]:
        """Get left hand from detected hands"""
        for hand in hands_data:
            if hand.handedness == "Left":
                return hand
        return None
    
    def reset_history(self) -> None:
        """Reset swipe history"""
        self.swipe_history.clear()
