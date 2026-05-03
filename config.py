"""
Global Configuration for AI-Powered Hand Gesture Recognition System
Author: Advanced AI System
Description: Centralized configuration management with environment-specific settings
"""

import os
from pathlib import Path
from dataclasses import dataclass
from typing import Tuple, Dict, Any
import json

# ============================================================================
# PROJECT PATHS
# ============================================================================
PROJECT_ROOT = Path(__file__).parent
SRC_DIR = PROJECT_ROOT / "src"
MODELS_DIR = PROJECT_ROOT / "models"
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
ASSETS_DIR = PROJECT_ROOT / "assets"

# Create directories if they don't exist
for directory in [MODELS_DIR, DATA_DIR, LOGS_DIR, ASSETS_DIR]:
    directory.mkdir(exist_ok=True)

# ============================================================================
# CAMERA CONFIGURATION
# ============================================================================
@dataclass
class CameraConfig:
    """Camera capture settings"""
    device_id: int = 0
    width: int = 800  # Increased from 640 for better visibility
    height: int = 600  # Increased from 480 for better visibility
    fps: int = 30
    buffer_size: int = 10  # For dynamic gesture detection
    flip_horizontal: bool = True
    backend: str = "auto"  # auto, dshow, v4l2, avfoundation
    
    # Window positioning
    window_name: str = "Gesture Control"
    window_position_x: int = -1  # -1 means auto-calculate (right corner)
    window_position_y: int = 50  # Top-right corner
    window_width: int = 800  # Display width (increased)
    window_height: int = 600  # Display height (increased)


# ============================================================================
# HAND DETECTION CONFIGURATION
# ============================================================================
@dataclass
class DetectionConfig:
    """MediaPipe hand detection settings"""
    max_num_hands: int = 2
    min_detection_confidence: float = 0.7
    min_tracking_confidence: float = 0.5
    model_complexity: int = 1  # 0=lite, 1=full
    static_image_mode: bool = False
    
    # Performance optimization
    use_gpu: bool = False
    enable_segmentation: bool = False


# ============================================================================
# GESTURE RECOGNITION CONFIGURATION
# ============================================================================
@dataclass
class GestureConfig:
    """Gesture classification settings"""
    # Model paths
    cnn_model_path: str = str(MODELS_DIR / "gesture_cnn.h5")
    lstm_model_path: str = str(MODELS_DIR / "gesture_lstm.h5")
    scaler_path: str = str(MODELS_DIR / "scaler.pkl")
    label_encoder_path: str = str(MODELS_DIR / "label_encoder.pkl")
    
    # Classification thresholds
    confidence_threshold: float = 0.75
    static_gesture_threshold: float = 0.8
    dynamic_gesture_threshold: float = 0.7
    
    # Smoothing parameters
    use_kalman_filter: bool = True
    use_ema_smoothing: bool = True
    ema_alpha: float = 0.3  # Exponential moving average weight
    
    # Temporal parameters
    gesture_hold_frames: int = 5  # Frames to confirm gesture
    gesture_cooldown_ms: int = 500  # Milliseconds between same gesture
    dynamic_gesture_window: int = 15  # Frames for dynamic gestures
    
    # Feature engineering
    normalize_landmarks: bool = True
    compute_angles: bool = True
    compute_distances: bool = True
    compute_velocities: bool = True


# ============================================================================
# ACTION CONFIGURATION
# ============================================================================
@dataclass
class ActionConfig:
    """Action execution settings"""
    # Virtual Mouse
    mouse_smoothing: float = 0.5
    mouse_sensitivity: float = 1.5
    click_hold_frames: int = 10
    drag_threshold: float = 0.02
    scroll_speed: int = 20
    
    # Volume Control
    volume_min_distance: float = 0.02
    volume_max_distance: float = 0.2
    volume_smoothing: float = 0.3
    
    # Brightness Control
    brightness_min: int = 10
    brightness_max: int = 100
    brightness_step: int = 5
    
    # Presentation Control
    swipe_threshold: float = 0.15
    swipe_min_velocity: float = 0.5
    
    # System Commands
    command_cooldown_ms: int = 2000
    enable_system_commands: bool = True
    
    # Event Queue
    queue_max_size: int = 100
    event_priority_levels: int = 5
    debounce_time_ms: int = 300


# ============================================================================
# UI CONFIGURATION
# ============================================================================
@dataclass
class UIConfig:
    """User interface settings"""
    window_title: str = "AI Hand Gesture Recognition System"
    window_width: int = 1400
    window_height: int = 900
    
    # Theme
    theme: str = "dark"  # dark, light
    primary_color: str = "#00D9FF"
    secondary_color: str = "#FF6B6B"
    background_color: str = "#1E1E1E"
    text_color: str = "#FFFFFF"
    
    # Dashboard
    show_fps: bool = True
    show_landmarks: bool = True
    show_gesture_name: bool = True
    show_confidence: bool = True
    show_metrics: bool = True
    
    # Overlay
    landmark_color: Tuple[int, int, int] = (0, 255, 0)
    connection_color: Tuple[int, int, int] = (255, 0, 255)
    text_color_bgr: Tuple[int, int, int] = (255, 255, 255)
    overlay_alpha: float = 0.6
    
    # Fonts
    font_scale: float = 0.6
    font_thickness: int = 2


# ============================================================================
# PERFORMANCE CONFIGURATION
# ============================================================================
@dataclass
class PerformanceConfig:
    """Performance optimization settings"""
    # Threading
    use_threading: bool = True
    num_worker_threads: int = 2
    
    # Frame processing
    target_fps: int = 30
    max_frame_skip: int = 2
    enable_frame_skip: bool = True
    
    # Model optimization
    use_model_quantization: bool = False
    use_tensorrt: bool = False
    use_onnx: bool = False
    
    # Caching
    enable_feature_cache: bool = True
    cache_size: int = 100
    
    # Profiling
    enable_profiling: bool = False
    log_performance_metrics: bool = True
    metrics_log_interval: int = 100  # frames


# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
@dataclass
class LoggingConfig:
    """Logging settings"""
    log_level: str = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    log_to_file: bool = True
    log_to_console: bool = True
    log_file_path: str = str(LOGS_DIR / "gesture_system.log")
    max_log_size_mb: int = 10
    backup_count: int = 5
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


# ============================================================================
# GESTURE DEFINITIONS
# ============================================================================
class GestureTypes:
    """Enumeration of all supported gestures"""
    # Static Gestures
    PALM_OPEN = "palm_open"
    FIST = "fist"
    PEACE = "peace"
    THUMBS_UP = "thumbs_up"
    THUMBS_DOWN = "thumbs_down"
    OK_SIGN = "ok_sign"
    POINTING = "pointing"
    
    # Number Gestures (0-9)
    ZERO = "zero"
    ONE = "one"
    TWO = "two"
    THREE = "three"
    FOUR = "four"
    FIVE = "five"
    SIX = "six"
    SEVEN = "seven"
    EIGHT = "eight"
    NINE = "nine"
    
    # Dynamic Gestures
    SWIPE_LEFT = "swipe_left"
    SWIPE_RIGHT = "swipe_right"
    SWIPE_UP = "swipe_up"
    SWIPE_DOWN = "swipe_down"
    CIRCLE_CLOCKWISE = "circle_clockwise"
    CIRCLE_COUNTER_CLOCKWISE = "circle_counter_clockwise"
    PINCH = "pinch"
    SPREAD = "spread"
    
    # Mouse Gestures
    CURSOR_MOVE = "cursor_move"
    LEFT_CLICK = "left_click"
    RIGHT_CLICK = "right_click"
    DRAG = "drag"
    SCROLL = "scroll"
    
    # Control Gestures
    VOLUME_CONTROL = "volume_control"
    BRIGHTNESS_CONTROL = "brightness_control"
    
    # None
    NONE = "none"


# ============================================================================
# ACTION MAPPINGS
# ============================================================================
GESTURE_ACTION_MAP: Dict[str, str] = {
    # Virtual Mouse Mode
    GestureTypes.POINTING: "mouse_move",
    GestureTypes.PINCH: "left_click",
    GestureTypes.PEACE: "right_click",
    GestureTypes.FIST: "drag_start",
    GestureTypes.PALM_OPEN: "drag_stop",
    
    # Volume Control Mode
    GestureTypes.THUMBS_UP: "volume_up",
    GestureTypes.THUMBS_DOWN: "volume_down",
    
    # Presentation Mode
    GestureTypes.SWIPE_RIGHT: "next_slide",
    GestureTypes.SWIPE_LEFT: "previous_slide",
    GestureTypes.POINTING: "pointer_mode",
    
    # System Commands
    GestureTypes.OK_SIGN: "screenshot",
    GestureTypes.CIRCLE_CLOCKWISE: "open_chrome",
    GestureTypes.CIRCLE_COUNTER_CLOCKWISE: "lock_screen",
}


# ============================================================================
# MODE DEFINITIONS
# ============================================================================
class OperationModes:
    """System operation modes"""
    MOUSE_MODE = "mouse_mode"  # Mouse operations with right hand
    GAMING_MODE = "gaming_mode"  # Gaming controls with gestures
    RACING_MODE = "racing_mode"  # Racing game controls with palm gestures
    VIRTUAL_MOUSE = "virtual_mouse"  # Legacy mode
    VOLUME_CONTROL = "volume_control"
    BRIGHTNESS_CONTROL = "brightness_control"
    PRESENTATION = "presentation"
    CALCULATOR = "calculator"
    SYSTEM_COMMANDS = "system_commands"
    IDLE = "idle"


# ============================================================================
# GLOBAL CONFIGURATION INSTANCE
# ============================================================================
class Config:
    """Global configuration manager"""
    
    def __init__(self):
        self.camera = CameraConfig()
        self.detection = DetectionConfig()
        self.gesture = GestureConfig()
        self.action = ActionConfig()
        self.ui = UIConfig()
        self.performance = PerformanceConfig()
        self.logging = LoggingConfig()
        
        self.current_mode = OperationModes.VIRTUAL_MOUSE
        self.is_running = False
        self.debug_mode = False
    
    def load_from_file(self, config_path: str) -> None:
        """Load configuration from JSON file"""
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config_data = json.load(f)
                self._update_from_dict(config_data)
    
    def save_to_file(self, config_path: str) -> None:
        """Save configuration to JSON file"""
        config_data = self.to_dict()
        with open(config_path, 'w') as f:
            json.dump(config_data, f, indent=4)
    
    def _update_from_dict(self, config_data: Dict[str, Any]) -> None:
        """Update configuration from dictionary"""
        for key, value in config_data.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            "camera": self.camera.__dict__,
            "detection": self.detection.__dict__,
            "gesture": self.gesture.__dict__,
            "action": self.action.__dict__,
            "ui": self.ui.__dict__,
            "performance": self.performance.__dict__,
            "logging": self.logging.__dict__,
            "current_mode": self.current_mode,
            "debug_mode": self.debug_mode,
        }
    
    def reset_to_defaults(self) -> None:
        """Reset all configurations to default values"""
        self.__init__()


# Global config instance
config = Config()


# ============================================================================
# CONSTANTS
# ============================================================================
# MediaPipe landmark indices
LANDMARK_INDICES = {
    "WRIST": 0,
    "THUMB_CMC": 1,
    "THUMB_MCP": 2,
    "THUMB_IP": 3,
    "THUMB_TIP": 4,
    "INDEX_FINGER_MCP": 5,
    "INDEX_FINGER_PIP": 6,
    "INDEX_FINGER_DIP": 7,
    "INDEX_FINGER_TIP": 8,
    "MIDDLE_FINGER_MCP": 9,
    "MIDDLE_FINGER_PIP": 10,
    "MIDDLE_FINGER_DIP": 11,
    "MIDDLE_FINGER_TIP": 12,
    "RING_FINGER_MCP": 13,
    "RING_FINGER_PIP": 14,
    "RING_FINGER_DIP": 15,
    "RING_FINGER_TIP": 16,
    "PINKY_MCP": 17,
    "PINKY_PIP": 18,
    "PINKY_DIP": 19,
    "PINKY_TIP": 20,
}

# Finger tip indices
FINGER_TIPS = [4, 8, 12, 16, 20]
FINGER_PIPS = [2, 6, 10, 14, 18]

# Performance targets
TARGET_LATENCY_MS = 50
TARGET_FPS = 30
MIN_ACCEPTABLE_FPS = 20

# Version
VERSION = "1.0.0"
PROJECT_NAME = "AI-Powered Hand Gesture Recognition System"
