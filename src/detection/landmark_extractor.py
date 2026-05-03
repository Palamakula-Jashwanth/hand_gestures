"""
Landmark Extractor Module
Extract and normalize hand landmarks for gesture recognition
Time Complexity: O(n) where n=21 landmarks
Space Complexity: O(n)
"""

import numpy as np
from typing import List, Tuple, Optional
from .hand_detector import HandLandmarks
from config import LANDMARK_INDICES, FINGER_TIPS, FINGER_PIPS


class LandmarkExtractor:
    """
    Extract and process hand landmarks for feature engineering
    Provides normalized, centered, and scaled landmark representations
    """
    
    def __init__(self):
        """Initialize landmark extractor"""
        self.reference_point = "WRIST"  # Reference for normalization
    
    def extract_normalized_landmarks(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract landmarks normalized to [0, 1] range
        Args:
            hand_data: HandLandmarks object
        Returns:
            Array of shape (21, 3) with normalized coordinates
        Time Complexity: O(n) where n=21
        """
        landmarks = np.array(hand_data.landmarks)
        return landmarks
    
    def extract_centered_landmarks(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract landmarks centered at wrist (translation invariant)
        Args:
            hand_data: HandLandmarks object
        Returns:
            Array of shape (21, 3) centered at origin
        Time Complexity: O(n)
        """
        landmarks = np.array(hand_data.landmarks)
        wrist = landmarks[LANDMARK_INDICES["WRIST"]]
        
        # Center at wrist
        centered = landmarks - wrist
        
        return centered
    
    def extract_scale_invariant_landmarks(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract landmarks normalized by hand size (scale invariant)
        Args:
            hand_data: HandLandmarks object
        Returns:
            Array of shape (21, 3) scale-normalized
        Time Complexity: O(n)
        """
        landmarks = np.array(hand_data.landmarks)
        
        # Center at wrist
        wrist = landmarks[LANDMARK_INDICES["WRIST"]]
        centered = landmarks - wrist
        
        # Calculate hand size (max distance from wrist)
        distances = np.linalg.norm(centered, axis=1)
        hand_size = np.max(distances)
        
        # Normalize by hand size
        if hand_size > 0:
            normalized = centered / hand_size
        else:
            normalized = centered
        
        return normalized
    
    def extract_finger_states(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract binary finger states (extended=1, folded=0)
        Args:
            hand_data: HandLandmarks object
        Returns:
            Array of shape (5,) with finger states [thumb, index, middle, ring, pinky]
        Time Complexity: O(1) - fixed 5 fingers
        """
        landmarks = hand_data.landmarks
        finger_states = []
        
        # Thumb (special case - check x-coordinate)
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
        
        return np.array(finger_states)
    
    def extract_fingertip_positions(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract fingertip positions
        Returns:
            Array of shape (5, 3) with fingertip coordinates
        Time Complexity: O(1)
        """
        landmarks = hand_data.landmarks
        fingertips = []
        
        for tip_idx in FINGER_TIPS:
            fingertips.append(landmarks[tip_idx])
        
        return np.array(fingertips)
    
    def get_palm_center(
        self,
        hand_data: HandLandmarks
    ) -> Tuple[float, float, float]:
        """
        Calculate palm center (average of palm landmarks)
        Time Complexity: O(1)
        """
        landmarks = hand_data.landmarks
        
        # Palm landmarks: wrist + base of each finger
        palm_indices = [
            LANDMARK_INDICES["WRIST"],
            LANDMARK_INDICES["INDEX_FINGER_MCP"],
            LANDMARK_INDICES["MIDDLE_FINGER_MCP"],
            LANDMARK_INDICES["RING_FINGER_MCP"],
            LANDMARK_INDICES["PINKY_MCP"],
        ]
        
        palm_landmarks = [landmarks[i] for i in palm_indices]
        palm_center = np.mean(palm_landmarks, axis=0)
        
        return tuple(palm_center)
    
    def get_hand_orientation(
        self,
        hand_data: HandLandmarks
    ) -> float:
        """
        Calculate hand orientation angle (radians)
        Based on wrist to middle finger MCP vector
        Time Complexity: O(1)
        """
        landmarks = hand_data.landmarks
        
        wrist = np.array(landmarks[LANDMARK_INDICES["WRIST"]])
        middle_mcp = np.array(landmarks[LANDMARK_INDICES["MIDDLE_FINGER_MCP"]])
        
        # Calculate angle
        vector = middle_mcp - wrist
        angle = np.arctan2(vector[1], vector[0])
        
        return angle
    
    def get_hand_size(
        self,
        hand_data: HandLandmarks
    ) -> float:
        """
        Calculate hand size (wrist to middle fingertip distance)
        Time Complexity: O(1)
        """
        landmarks = hand_data.landmarks
        
        wrist = np.array(landmarks[LANDMARK_INDICES["WRIST"]])
        middle_tip = np.array(landmarks[LANDMARK_INDICES["MIDDLE_FINGER_TIP"]])
        
        distance = np.linalg.norm(middle_tip - wrist)
        
        return distance
    
    def extract_landmark_vector(
        self,
        hand_data: HandLandmarks,
        flatten: bool = True
    ) -> np.ndarray:
        """
        Extract landmarks as flat vector for ML models
        Args:
            hand_data: HandLandmarks object
            flatten: If True, return shape (63,), else (21, 3)
        Returns:
            Landmark vector
        Time Complexity: O(n)
        """
        landmarks = self.extract_scale_invariant_landmarks(hand_data)
        
        if flatten:
            return landmarks.flatten()
        return landmarks
    
    def get_landmark_by_name(
        self,
        hand_data: HandLandmarks,
        name: str
    ) -> Tuple[float, float, float]:
        """
        Get specific landmark by name
        Time Complexity: O(1)
        """
        return hand_data.get_landmark_by_name(name)
    
    def calculate_distance(
        self,
        hand_data: HandLandmarks,
        landmark1_name: str,
        landmark2_name: str
    ) -> float:
        """
        Calculate Euclidean distance between two landmarks
        Time Complexity: O(1)
        """
        lm1 = np.array(self.get_landmark_by_name(hand_data, landmark1_name))
        lm2 = np.array(self.get_landmark_by_name(hand_data, landmark2_name))
        
        distance = np.linalg.norm(lm2 - lm1)
        
        return distance
    
    def calculate_angle(
        self,
        hand_data: HandLandmarks,
        landmark1_name: str,
        landmark2_name: str,
        landmark3_name: str
    ) -> float:
        """
        Calculate angle at landmark2 formed by landmark1-landmark2-landmark3
        Returns angle in degrees
        Time Complexity: O(1)
        """
        lm1 = np.array(self.get_landmark_by_name(hand_data, landmark1_name))
        lm2 = np.array(self.get_landmark_by_name(hand_data, landmark2_name))
        lm3 = np.array(self.get_landmark_by_name(hand_data, landmark3_name))
        
        # Vectors
        v1 = lm1 - lm2
        v2 = lm3 - lm2
        
        # Angle using dot product
        cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-6)
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angle = np.arccos(cos_angle)
        
        return np.degrees(angle)
