"""
Feature Engineer Module
Advanced feature extraction for gesture classification
Time Complexity: O(n) where n=21 landmarks
Space Complexity: O(m) where m=number of features
"""

import numpy as np
from typing import Dict, List, Tuple, Optional
from .hand_detector import HandLandmarks
from .landmark_extractor import LandmarkExtractor
from config import LANDMARK_INDICES, FINGER_TIPS, FINGER_PIPS


class FeatureEngineer:
    """
    Extract high-level features from hand landmarks for ML models
    Features include: angles, distances, ratios, finger states, palm properties
    """
    
    def __init__(self):
        """Initialize feature engineer"""
        self.landmark_extractor = LandmarkExtractor()
        self.feature_names = []
        self._build_feature_names()
    
    def _build_feature_names(self) -> None:
        """Build feature name list for reference"""
        self.feature_names = []
        
        # Landmark coordinates (63 features)
        for i in range(21):
            self.feature_names.extend([f"lm{i}_x", f"lm{i}_y", f"lm{i}_z"])
        
        # Finger states (5 features)
        fingers = ["thumb", "index", "middle", "ring", "pinky"]
        for finger in fingers:
            self.feature_names.append(f"{finger}_extended")
        
        # Finger angles (20 features - 4 angles per finger)
        for finger in fingers:
            for joint in ["mcp", "pip", "dip", "tip"]:
                self.feature_names.append(f"{finger}_{joint}_angle")
        
        # Inter-finger distances (10 features)
        for i in range(len(fingers)):
            for j in range(i + 1, len(fingers)):
                self.feature_names.append(f"dist_{fingers[i]}_{fingers[j]}")
        
        # Palm features (5 features)
        self.feature_names.extend([
            "palm_size",
            "hand_orientation",
            "hand_openness",
            "aspect_ratio",
            "palm_center_x"
        ])
    
    def extract_all_features(
        self,
        hand_data: HandLandmarks
    ) -> np.ndarray:
        """
        Extract complete feature vector for ML model
        Returns:
            Feature vector of shape (103,)
        Time Complexity: O(n) where n=21 landmarks
        """
        features = []
        
        # 1. Normalized landmark coordinates (63 features)
        landmarks = self.landmark_extractor.extract_scale_invariant_landmarks(hand_data)
        features.extend(landmarks.flatten())
        
        # 2. Finger states (5 features)
        finger_states = self.landmark_extractor.extract_finger_states(hand_data)
        features.extend(finger_states)
        
        # 3. Finger angles (20 features)
        finger_angles = self._extract_finger_angles(hand_data)
        features.extend(finger_angles)
        
        # 4. Inter-finger distances (10 features)
        finger_distances = self._extract_finger_distances(hand_data)
        features.extend(finger_distances)
        
        # 5. Palm features (5 features)
        palm_features = self._extract_palm_features(hand_data)
        features.extend(palm_features)
        
        return np.array(features)
    
    def _extract_finger_angles(
        self,
        hand_data: HandLandmarks
    ) -> List[float]:
        """
        Extract angles at each finger joint
        Time Complexity: O(1) - fixed 20 angles
        """
        angles = []
        
        # Finger definitions
        fingers = [
            ("THUMB", ["THUMB_CMC", "THUMB_MCP", "THUMB_IP", "THUMB_TIP"]),
            ("INDEX_FINGER", ["INDEX_FINGER_MCP", "INDEX_FINGER_PIP", "INDEX_FINGER_DIP", "INDEX_FINGER_TIP"]),
            ("MIDDLE_FINGER", ["MIDDLE_FINGER_MCP", "MIDDLE_FINGER_PIP", "MIDDLE_FINGER_DIP", "MIDDLE_FINGER_TIP"]),
            ("RING_FINGER", ["RING_FINGER_MCP", "RING_FINGER_PIP", "RING_FINGER_DIP", "RING_FINGER_TIP"]),
            ("PINKY", ["PINKY_MCP", "PINKY_PIP", "PINKY_DIP", "PINKY_TIP"]),
        ]
        
        for finger_name, joints in fingers:
            # Calculate angle at each joint
            for i in range(1, len(joints) - 1):
                try:
                    angle = self.landmark_extractor.calculate_angle(
                        hand_data,
                        joints[i - 1],
                        joints[i],
                        joints[i + 1]
                    )
                    angles.append(angle)
                except:
                    angles.append(0.0)
            
            # Add one more angle for consistency (20 total)
            angles.append(0.0)
        
        return angles
    
    def _extract_finger_distances(
        self,
        hand_data: HandLandmarks
    ) -> List[float]:
        """
        Extract distances between fingertips
        Time Complexity: O(1) - fixed 10 distances
        """
        distances = []
        
        finger_tips = ["THUMB_TIP", "INDEX_FINGER_TIP", "MIDDLE_FINGER_TIP", "RING_FINGER_TIP", "PINKY_TIP"]
        
        # Calculate pairwise distances
        for i in range(len(finger_tips)):
            for j in range(i + 1, len(finger_tips)):
                dist = self.landmark_extractor.calculate_distance(
                    hand_data,
                    finger_tips[i],
                    finger_tips[j]
                )
                distances.append(dist)
        
        return distances
    
    def _extract_palm_features(
        self,
        hand_data: HandLandmarks
    ) -> List[float]:
        """
        Extract palm-related features
        Time Complexity: O(1)
        """
        features = []
        
        # Palm size
        palm_size = self.landmark_extractor.get_hand_size(hand_data)
        features.append(palm_size)
        
        # Hand orientation
        orientation = self.landmark_extractor.get_hand_orientation(hand_data)
        features.append(orientation)
        
        # Hand openness (average distance from palm center to fingertips)
        palm_center = np.array(self.landmark_extractor.get_palm_center(hand_data))
        fingertips = self.landmark_extractor.extract_fingertip_positions(hand_data)
        openness = np.mean([np.linalg.norm(tip - palm_center) for tip in fingertips])
        features.append(openness)
        
        # Aspect ratio (width/height of bounding box)
        bbox = hand_data.bbox
        aspect_ratio = bbox[2] / max(bbox[3], 1)
        features.append(aspect_ratio)
        
        # Palm center x-coordinate (for left/right detection)
        features.append(palm_center[0])
        
        return features
    
    def extract_gesture_specific_features(
        self,
        hand_data: HandLandmarks,
        gesture_type: str
    ) -> Dict[str, float]:
        """
        Extract features specific to certain gesture types
        Time Complexity: O(1)
        """
        features = {}
        
        if gesture_type == "pinch":
            # Thumb-index distance
            features["pinch_distance"] = self.landmark_extractor.calculate_distance(
                hand_data, "THUMB_TIP", "INDEX_FINGER_TIP"
            )
        
        elif gesture_type == "volume_control":
            # Thumb-index distance for volume
            features["volume_distance"] = self.landmark_extractor.calculate_distance(
                hand_data, "THUMB_TIP", "INDEX_FINGER_TIP"
            )
        
        elif gesture_type == "pointing":
            # Index finger extension
            finger_states = self.landmark_extractor.extract_finger_states(hand_data)
            features["index_extended"] = finger_states[1]
            features["other_fingers_folded"] = 1 - np.mean(finger_states[[0, 2, 3, 4]])
        
        elif gesture_type == "fist":
            # All fingers folded
            finger_states = self.landmark_extractor.extract_finger_states(hand_data)
            features["all_folded"] = 1 - np.mean(finger_states)
        
        elif gesture_type == "palm_open":
            # All fingers extended
            finger_states = self.landmark_extractor.extract_finger_states(hand_data)
            features["all_extended"] = np.mean(finger_states)
        
        return features
    
    def get_feature_count(self) -> int:
        """Get total number of features"""
        return len(self.feature_names)
    
    def get_feature_names(self) -> List[str]:
        """Get list of feature names"""
        return self.feature_names.copy()
    
    def normalize_features(
        self,
        features: np.ndarray,
        mean: Optional[np.ndarray] = None,
        std: Optional[np.ndarray] = None
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Normalize features using z-score normalization
        Returns: (normalized_features, mean, std)
        Time Complexity: O(m) where m=number of features
        """
        if mean is None:
            mean = np.mean(features, axis=0)
        if std is None:
            std = np.std(features, axis=0)
        
        # Avoid division by zero
        std = np.where(std == 0, 1, std)
        
        normalized = (features - mean) / std
        
        return normalized, mean, std
