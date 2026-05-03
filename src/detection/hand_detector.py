"""
Hand Detector Module
MediaPipe Hands wrapper for real-time hand detection
Time Complexity: O(1) per frame (MediaPipe internal optimization)
Space Complexity: O(k) where k is max_num_hands
"""

import cv2
import mediapipe as mp
import numpy as np
from typing import Optional, List, Tuple, Dict, Any
from dataclasses import dataclass
from config import config, LANDMARK_INDICES


@dataclass
class HandLandmarks:
    """Container for hand landmark data"""
    landmarks: List[Tuple[float, float, float]]  # (x, y, z) normalized coordinates
    handedness: str  # "Left" or "Right"
    confidence: float
    bbox: Tuple[int, int, int, int]  # (x_min, y_min, width, height)
    
    def get_landmark(self, index: int) -> Tuple[float, float, float]:
        """Get specific landmark by index"""
        return self.landmarks[index]
    
    def get_landmark_by_name(self, name: str) -> Tuple[float, float, float]:
        """Get landmark by name (e.g., 'WRIST', 'INDEX_FINGER_TIP')"""
        index = LANDMARK_INDICES.get(name)
        if index is not None:
            return self.landmarks[index]
        raise ValueError(f"Unknown landmark name: {name}")


class HandDetector:
    """
    High-performance hand detector using MediaPipe Hands
    Singleton pattern for resource efficiency
    """
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize MediaPipe Hands"""
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = True
        
        # MediaPipe setup
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        # Initialize hands detector
        self.hands = self.mp_hands.Hands(
            static_image_mode=config.detection.static_image_mode,
            max_num_hands=config.detection.max_num_hands,
            min_detection_confidence=config.detection.min_detection_confidence,
            min_tracking_confidence=config.detection.min_tracking_confidence,
            model_complexity=config.detection.model_complexity,
        )
        
        # Statistics
        self.total_detections = 0
        self.successful_detections = 0
        
        print(f"✓ HandDetector initialized (max_hands={config.detection.max_num_hands})")
    
    def detect(self, frame: np.ndarray) -> List[HandLandmarks]:
        """
        Detect hands in frame and extract landmarks
        Args:
            frame: BGR image from camera
        Returns:
            List of HandLandmarks objects
        Time Complexity: O(1) - MediaPipe optimized
        """
        self.total_detections += 1
        
        # Convert BGR to RGB (MediaPipe requirement)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process frame
        results = self.hands.process(rgb_frame)
        
        # Extract hand landmarks
        hands_data = []
        
        if results.multi_hand_landmarks and results.multi_handedness:
            self.successful_detections += 1
            
            for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness
            ):
                # Extract landmarks
                landmarks = []
                for landmark in hand_landmarks.landmark:
                    landmarks.append((landmark.x, landmark.y, landmark.z))
                
                # Get handedness
                hand_label = handedness.classification[0].label
                hand_confidence = handedness.classification[0].score
                
                # Calculate bounding box
                bbox = self._calculate_bbox(landmarks, frame.shape)
                
                # Create HandLandmarks object
                hand_data = HandLandmarks(
                    landmarks=landmarks,
                    handedness=hand_label,
                    confidence=hand_confidence,
                    bbox=bbox
                )
                
                hands_data.append(hand_data)
        
        return hands_data
    
    def _calculate_bbox(
        self,
        landmarks: List[Tuple[float, float, float]],
        frame_shape: Tuple[int, int, int]
    ) -> Tuple[int, int, int, int]:
        """
        Calculate bounding box from landmarks
        Time Complexity: O(n) where n=21 landmarks
        """
        h, w = frame_shape[:2]
        
        # Get min/max coordinates
        x_coords = [lm[0] * w for lm in landmarks]
        y_coords = [lm[1] * h for lm in landmarks]
        
        x_min = int(min(x_coords))
        y_min = int(min(y_coords))
        x_max = int(max(x_coords))
        y_max = int(max(y_coords))
        
        # Add padding
        padding = 20
        x_min = max(0, x_min - padding)
        y_min = max(0, y_min - padding)
        x_max = min(w, x_max + padding)
        y_max = min(h, y_max + padding)
        
        width = x_max - x_min
        height = y_max - y_min
        
        return (x_min, y_min, width, height)
    
    def draw_landmarks(
        self,
        frame: np.ndarray,
        hands_data: List[HandLandmarks],
        draw_bbox: bool = False  # Disabled by default for cleaner look
    ) -> np.ndarray:
        """
        Draw hand landmarks and connections on frame with professional thin green lines
        Args:
            frame: Image to draw on
            hands_data: List of detected hands
            draw_bbox: Whether to draw bounding box
        Returns:
            Frame with drawings
        Time Complexity: O(k * m) where k=hands, m=landmarks
        """
        annotated_frame = frame.copy()
        h, w = frame.shape[:2]
        
        # Professional styling - thin green lines
        landmark_style = self.mp_drawing.DrawingSpec(
            color=(0, 255, 0),      # Green color (BGR)
            thickness=2,             # Thin circles for landmarks
            circle_radius=2          # Small circles
        )
        
        connection_style = self.mp_drawing.DrawingSpec(
            color=(0, 255, 0),      # Green color (BGR)
            thickness=1              # Very thin lines for connections
        )
        
        for hand_data in hands_data:
            # Convert to MediaPipe format for drawing
            from mediapipe.framework.formats import landmark_pb2
            mp_landmarks = landmark_pb2.NormalizedLandmarkList()
            for lm in hand_data.landmarks:
                landmark = mp_landmarks.landmark.add()
                landmark.x = lm[0]
                landmark.y = lm[1]
                landmark.z = lm[2]
            
            # Draw landmarks with professional thin green style
            self.mp_drawing.draw_landmarks(
                annotated_frame,
                mp_landmarks,
                self.mp_hands.HAND_CONNECTIONS,
                landmark_style,      # Custom landmark style
                connection_style     # Custom connection style
            )
            
            # Draw bounding box (optional)
            if draw_bbox:
                x, y, bbox_w, bbox_h = hand_data.bbox
                cv2.rectangle(
                    annotated_frame,
                    (x, y),
                    (x + bbox_w, y + bbox_h),
                    (0, 255, 0),
                    2
                )
                
                # Draw handedness label
                label = f"{hand_data.handedness} ({hand_data.confidence:.2f})"
                cv2.putText(
                    annotated_frame,
                    label,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )
        
        return annotated_frame
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get detection statistics
        Time Complexity: O(1)
        """
        detection_rate = (
            self.successful_detections / max(self.total_detections, 1)
        )
        
        return {
            "total_detections": self.total_detections,
            "successful_detections": self.successful_detections,
            "detection_rate": round(detection_rate, 3),
        }
    
    def reset_statistics(self) -> None:
        """Reset statistics counters"""
        self.total_detections = 0
        self.successful_detections = 0
    
    def close(self) -> None:
        """Cleanup MediaPipe resources"""
        if hasattr(self, 'hands'):
            self.hands.close()
        print("✓ HandDetector closed")
    
    def __del__(self):
        """Cleanup on deletion"""
        self.close()


# Singleton instance
hand_detector = HandDetector()
