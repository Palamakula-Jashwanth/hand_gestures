"""
Frame Buffer Module
Circular buffer for storing frame history (dynamic gesture detection)
Time Complexity: O(1) for all operations
Space Complexity: O(n) where n is buffer size
"""

from collections import deque
from typing import Optional, List
import numpy as np
from config import config


class FrameBuffer:
    """
    Circular buffer for frame history using collections.deque
    Optimized for dynamic gesture detection requiring temporal information
    """
    
    def __init__(self, max_size: Optional[int] = None):
        """
        Initialize frame buffer
        Args:
            max_size: Maximum number of frames to store (default from config)
        Time Complexity: O(1)
        """
        self.max_size = max_size or config.camera.buffer_size
        self.buffer: deque = deque(maxlen=self.max_size)
        self.timestamps: deque = deque(maxlen=self.max_size)
    
    def add(self, frame: np.ndarray, timestamp: float) -> None:
        """
        Add frame to buffer (automatically removes oldest if full)
        Args:
            frame: Video frame
            timestamp: Frame timestamp
        Time Complexity: O(1) - deque append is O(1)
        """
        self.buffer.append(frame)
        self.timestamps.append(timestamp)
    
    def get_latest(self) -> Optional[np.ndarray]:
        """
        Get most recent frame
        Time Complexity: O(1)
        """
        return self.buffer[-1] if self.buffer else None
    
    def get_oldest(self) -> Optional[np.ndarray]:
        """
        Get oldest frame in buffer
        Time Complexity: O(1)
        """
        return self.buffer[0] if self.buffer else None
    
    def get_all(self) -> List[np.ndarray]:
        """
        Get all frames in chronological order
        Time Complexity: O(n)
        """
        return list(self.buffer)
    
    def get_last_n(self, n: int) -> List[np.ndarray]:
        """
        Get last n frames
        Time Complexity: O(n)
        """
        return list(self.buffer)[-n:] if len(self.buffer) >= n else list(self.buffer)
    
    def get_timestamps(self) -> List[float]:
        """
        Get all timestamps
        Time Complexity: O(n)
        """
        return list(self.timestamps)
    
    def get_time_range(self) -> float:
        """
        Get time span of buffer (latest - oldest)
        Time Complexity: O(1)
        """
        if len(self.timestamps) < 2:
            return 0.0
        return self.timestamps[-1] - self.timestamps[0]
    
    def is_full(self) -> bool:
        """
        Check if buffer is at capacity
        Time Complexity: O(1)
        """
        return len(self.buffer) == self.max_size
    
    def size(self) -> int:
        """
        Get current buffer size
        Time Complexity: O(1)
        """
        return len(self.buffer)
    
    def clear(self) -> None:
        """
        Clear all frames from buffer
        Time Complexity: O(n)
        """
        self.buffer.clear()
        self.timestamps.clear()
    
    def get_frame_rate(self) -> float:
        """
        Calculate average frame rate from buffer
        Time Complexity: O(1)
        """
        if len(self.timestamps) < 2:
            return 0.0
        
        time_span = self.timestamps[-1] - self.timestamps[0]
        if time_span == 0:
            return 0.0
        
        return (len(self.timestamps) - 1) / time_span
    
    def __len__(self) -> int:
        """Get buffer size"""
        return len(self.buffer)
    
    def __repr__(self) -> str:
        """String representation"""
        return f"FrameBuffer(size={len(self.buffer)}/{self.max_size}, time_range={self.get_time_range():.2f}s)"
