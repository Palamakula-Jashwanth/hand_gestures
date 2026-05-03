"""
Gesture Type Definitions
Enumeration and metadata for all supported gestures
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import Dict, List


class GestureType(Enum):
    """Enumeration of all gesture types"""
    
    # Static Gestures
    PALM_OPEN = auto()
    FIST = auto()
    PEACE = auto()
    THUMBS_UP = auto()
    THUMBS_DOWN = auto()
    OK_SIGN = auto()
    POINTING = auto()
    
    # Number Gestures
    ZERO = auto()
    ONE = auto()
    TWO = auto()
    THREE = auto()
    FOUR = auto()
    FIVE = auto()
    SIX = auto()
    SEVEN = auto()
    EIGHT = auto()
    NINE = auto()
    
    # Dynamic Gestures
    SWIPE_LEFT = auto()
    SWIPE_RIGHT = auto()
    SWIPE_UP = auto()
    SWIPE_DOWN = auto()
    CIRCLE_CLOCKWISE = auto()
    CIRCLE_COUNTER_CLOCKWISE = auto()
    PINCH = auto()
    SPREAD = auto()
    
    # Control Gestures
    CURSOR_MOVE = auto()
    LEFT_CLICK = auto()
    RIGHT_CLICK = auto()
    DRAG = auto()
    SCROLL = auto()
    VOLUME_CONTROL = auto()
    BRIGHTNESS_CONTROL = auto()
    
    # Special
    NONE = auto()
    UNKNOWN = auto()


@dataclass
class GestureMetadata:
    """Metadata for each gesture"""
    name: str
    description: str
    category: str  # static, dynamic, control, number
    difficulty: str  # easy, medium, hard
    requires_motion: bool
    min_confidence: float


# Gesture metadata dictionary
GESTURE_METADATA: Dict[GestureType, GestureMetadata] = {
    GestureType.PALM_OPEN: GestureMetadata(
        name="Palm Open",
        description="All fingers extended, palm facing camera",
        category="static",
        difficulty="easy",
        requires_motion=False,
        min_confidence=0.8
    ),
    GestureType.FIST: GestureMetadata(
        name="Fist",
        description="All fingers closed",
        category="static",
        difficulty="easy",
        requires_motion=False,
        min_confidence=0.8
    ),
    GestureType.PEACE: GestureMetadata(
        name="Peace Sign",
        description="Index and middle fingers extended",
        category="static",
        difficulty="easy",
        requires_motion=False,
        min_confidence=0.8
    ),
    GestureType.THUMBS_UP: GestureMetadata(
        name="Thumbs Up",
        description="Thumb extended upward",
        category="static",
        difficulty="medium",
        requires_motion=False,
        min_confidence=0.75
    ),
    GestureType.THUMBS_DOWN: GestureMetadata(
        name="Thumbs Down",
        description="Thumb extended downward",
        category="static",
        difficulty="medium",
        requires_motion=False,
        min_confidence=0.75
    ),
    GestureType.OK_SIGN: GestureMetadata(
        name="OK Sign",
        description="Thumb and index finger forming circle",
        category="static",
        difficulty="medium",
        requires_motion=False,
        min_confidence=0.75
    ),
    GestureType.POINTING: GestureMetadata(
        name="Pointing",
        description="Index finger extended, others closed",
        category="static",
        difficulty="easy",
        requires_motion=False,
        min_confidence=0.8
    ),
    GestureType.SWIPE_LEFT: GestureMetadata(
        name="Swipe Left",
        description="Hand moves from right to left",
        category="dynamic",
        difficulty="easy",
        requires_motion=True,
        min_confidence=0.7
    ),
    GestureType.SWIPE_RIGHT: GestureMetadata(
        name="Swipe Right",
        description="Hand moves from left to right",
        category="dynamic",
        difficulty="easy",
        requires_motion=True,
        min_confidence=0.7
    ),
    GestureType.SWIPE_UP: GestureMetadata(
        name="Swipe Up",
        description="Hand moves upward",
        category="dynamic",
        difficulty="easy",
        requires_motion=True,
        min_confidence=0.7
    ),
    GestureType.SWIPE_DOWN: GestureMetadata(
        name="Swipe Down",
        description="Hand moves downward",
        category="dynamic",
        difficulty="easy",
        requires_motion=True,
        min_confidence=0.7
    ),
    GestureType.PINCH: GestureMetadata(
        name="Pinch",
        description="Thumb and index finger close together",
        category="control",
        difficulty="medium",
        requires_motion=False,
        min_confidence=0.75
    ),
    GestureType.VOLUME_CONTROL: GestureMetadata(
        name="Volume Control",
        description="Thumb-index distance controls volume",
        category="control",
        difficulty="medium",
        requires_motion=False,
        min_confidence=0.7
    ),
}


def get_gesture_name(gesture_type: GestureType) -> str:
    """Get human-readable gesture name"""
    metadata = GESTURE_METADATA.get(gesture_type)
    return metadata.name if metadata else gesture_type.name.replace("_", " ").title()


def get_gesture_description(gesture_type: GestureType) -> str:
    """Get gesture description"""
    metadata = GESTURE_METADATA.get(gesture_type)
    return metadata.description if metadata else "No description available"


def get_gestures_by_category(category: str) -> List[GestureType]:
    """Get all gestures in a category"""
    return [
        gesture_type
        for gesture_type, metadata in GESTURE_METADATA.items()
        if metadata.category == category
    ]


def is_dynamic_gesture(gesture_type: GestureType) -> bool:
    """Check if gesture requires motion"""
    metadata = GESTURE_METADATA.get(gesture_type)
    return metadata.requires_motion if metadata else False
