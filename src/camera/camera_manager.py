"""
Camera Manager Module
Handles webcam capture with threading and optimization
Time Complexity: O(1) per frame capture
Space Complexity: O(1) for single frame storage
"""

import cv2
import threading
import time
from typing import Optional, Tuple
import numpy as np
from config import config


class CameraManager:
    """
    Thread-safe camera capture manager with singleton pattern
    Optimized for real-time video processing
    """
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        """Singleton pattern implementation"""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize camera manager"""
        if hasattr(self, '_initialized'):
            return
        
        self._initialized = True
        self.cap: Optional[cv2.VideoCapture] = None
        self.frame: Optional[np.ndarray] = None
        self.is_running = False
        self.thread: Optional[threading.Thread] = None
        self.frame_lock = threading.Lock()
        
        # Configuration
        self.device_id = config.camera.device_id
        self.width = config.camera.width
        self.height = config.camera.height
        self.fps = config.camera.fps
        self.flip_horizontal = config.camera.flip_horizontal
        
        # Statistics
        self.total_frames = 0
        self.dropped_frames = 0
        self.last_frame_time = 0
    
    def start(self) -> bool:
        """
        Start camera capture in separate thread
        Returns: True if successful, False otherwise
        Time Complexity: O(1)
        """
        if self.is_running:
            return True
        
        # Initialize camera
        self.cap = cv2.VideoCapture(self.device_id)
        
        if not self.cap.isOpened():
            print(f"❌ Failed to open camera {self.device_id}")
            return False
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self.cap.set(cv2.CAP_PROP_FPS, self.fps)
        
        # Verify settings
        actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        actual_fps = int(self.cap.get(cv2.CAP_PROP_FPS))
        
        print(f"✓ Camera initialized: {actual_width}x{actual_height} @ {actual_fps}fps")
        
        # Start capture thread
        self.is_running = True
        self.thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.thread.start()
        
        return True
    
    def _capture_loop(self) -> None:
        """
        Main capture loop running in separate thread
        Time Complexity: O(∞) - continuous loop
        Space Complexity: O(1) - reuses frame buffer
        """
        while self.is_running:
            ret, frame = self.cap.read()
            
            if not ret:
                self.dropped_frames += 1
                time.sleep(0.001)  # Prevent busy waiting
                continue
            
            # Flip frame if configured
            if self.flip_horizontal:
                frame = cv2.flip(frame, 1)
            
            # Thread-safe frame update
            with self.frame_lock:
                self.frame = frame
                self.total_frames += 1
                self.last_frame_time = time.time()
    
    def read(self) -> Tuple[bool, Optional[np.ndarray]]:
        """
        Read latest frame (thread-safe)
        Returns: (success, frame)
        Time Complexity: O(1)
        """
        with self.frame_lock:
            if self.frame is None:
                return False, None
            return True, self.frame.copy()
    
    def get_frame_no_copy(self) -> Optional[np.ndarray]:
        """
        Get frame reference without copying (faster but not thread-safe for modifications)
        Time Complexity: O(1)
        """
        return self.frame
    
    def stop(self) -> None:
        """
        Stop camera capture and cleanup
        Time Complexity: O(1)
        """
        self.is_running = False
        
        if self.thread is not None:
            self.thread.join(timeout=2.0)
        
        if self.cap is not None:
            self.cap.release()
        
        print(f"✓ Camera stopped. Total frames: {self.total_frames}, Dropped: {self.dropped_frames}")
    
    def get_resolution(self) -> Tuple[int, int]:
        """Get current camera resolution"""
        return self.width, self.height
    
    def get_fps(self) -> int:
        """Get configured FPS"""
        return self.fps
    
    def is_available(self) -> bool:
        """Check if camera is available and running"""
        return self.is_running and self.frame is not None
    
    def get_statistics(self) -> dict:
        """
        Get camera statistics
        Time Complexity: O(1)
        """
        return {
            "total_frames": self.total_frames,
            "dropped_frames": self.dropped_frames,
            "drop_rate": self.dropped_frames / max(self.total_frames, 1),
            "is_running": self.is_running,
            "resolution": (self.width, self.height),
            "fps": self.fps,
        }
    
    def __del__(self):
        """Cleanup on deletion"""
        self.stop()


# Singleton instance
camera_manager = CameraManager()
