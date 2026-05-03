"""
FPS Counter Module
Real-time FPS calculation with exponential moving average
Time Complexity: O(1) per update
Space Complexity: O(1)
"""

import time
from typing import Optional


class FPSCounter:
    """
    Efficient FPS counter using exponential moving average
    Provides smooth FPS readings without storing frame history
    """
    
    def __init__(self, alpha: float = 0.1):
        """
        Initialize FPS counter
        Args:
            alpha: EMA smoothing factor (0-1), lower = smoother
        Time Complexity: O(1)
        """
        self.alpha = alpha
        self.fps: float = 0.0
        self.last_time: Optional[float] = None
        self.frame_count: int = 0
        self.start_time: float = time.time()
        
        # For average FPS calculation
        self.total_frames: int = 0
        self.total_time: float = 0.0
    
    def update(self) -> float:
        """
        Update FPS counter with new frame
        Returns: Current FPS
        Time Complexity: O(1) - constant time EMA calculation
        """
        current_time = time.time()
        
        if self.last_time is not None:
            # Calculate instantaneous FPS
            delta_time = current_time - self.last_time
            
            if delta_time > 0:
                instant_fps = 1.0 / delta_time
                
                # Exponential moving average for smooth FPS
                # EMA formula: EMA_new = alpha * value + (1 - alpha) * EMA_old
                self.fps = self.alpha * instant_fps + (1 - self.alpha) * self.fps
            
            self.total_time += delta_time
        else:
            # First frame
            self.fps = 0.0
        
        self.last_time = current_time
        self.frame_count += 1
        self.total_frames += 1
        
        return self.fps
    
    def get_fps(self) -> float:
        """
        Get current FPS (smoothed)
        Time Complexity: O(1)
        """
        return self.fps
    
    def get_average_fps(self) -> float:
        """
        Get average FPS since start
        Time Complexity: O(1)
        """
        if self.total_time == 0:
            return 0.0
        return self.total_frames / self.total_time
    
    def get_frame_count(self) -> int:
        """
        Get total frame count
        Time Complexity: O(1)
        """
        return self.frame_count
    
    def get_elapsed_time(self) -> float:
        """
        Get elapsed time since start
        Time Complexity: O(1)
        """
        return time.time() - self.start_time
    
    def reset(self) -> None:
        """
        Reset FPS counter
        Time Complexity: O(1)
        """
        self.fps = 0.0
        self.last_time = None
        self.frame_count = 0
        self.start_time = time.time()
        self.total_frames = 0
        self.total_time = 0.0
    
    def get_statistics(self) -> dict:
        """
        Get comprehensive statistics
        Time Complexity: O(1)
        """
        return {
            "current_fps": round(self.fps, 2),
            "average_fps": round(self.get_average_fps(), 2),
            "frame_count": self.frame_count,
            "elapsed_time": round(self.get_elapsed_time(), 2),
            "total_frames": self.total_frames,
        }
    
    def __repr__(self) -> str:
        """String representation"""
        return f"FPSCounter(fps={self.fps:.1f}, frames={self.frame_count})"


class PerformanceMonitor:
    """
    Advanced performance monitoring with multiple metrics
    Tracks FPS, latency, and processing time
    """
    
    def __init__(self):
        """Initialize performance monitor"""
        self.fps_counter = FPSCounter()
        self.latencies = []
        self.max_latency_samples = 100
        
        # Processing time tracking
        self.processing_times = {
            "detection": [],
            "classification": [],
            "action": [],
            "total": [],
        }
        self.max_time_samples = 50
    
    def update_fps(self) -> float:
        """Update and return FPS"""
        return self.fps_counter.update()
    
    def add_latency(self, latency_ms: float) -> None:
        """
        Add latency measurement
        Time Complexity: O(1) amortized
        """
        self.latencies.append(latency_ms)
        if len(self.latencies) > self.max_latency_samples:
            self.latencies.pop(0)
    
    def add_processing_time(self, stage: str, time_ms: float) -> None:
        """
        Add processing time for specific stage
        Time Complexity: O(1) amortized
        """
        if stage in self.processing_times:
            self.processing_times[stage].append(time_ms)
            if len(self.processing_times[stage]) > self.max_time_samples:
                self.processing_times[stage].pop(0)
    
    def get_average_latency(self) -> float:
        """Get average latency"""
        return sum(self.latencies) / len(self.latencies) if self.latencies else 0.0
    
    def get_max_latency(self) -> float:
        """Get maximum latency"""
        return max(self.latencies) if self.latencies else 0.0
    
    def get_average_processing_time(self, stage: str) -> float:
        """Get average processing time for stage"""
        times = self.processing_times.get(stage, [])
        return sum(times) / len(times) if times else 0.0
    
    def get_metrics(self) -> dict:
        """
        Get all performance metrics
        Time Complexity: O(n) where n is number of samples
        """
        return {
            "fps": self.fps_counter.get_fps(),
            "average_fps": self.fps_counter.get_average_fps(),
            "average_latency_ms": round(self.get_average_latency(), 2),
            "max_latency_ms": round(self.get_max_latency(), 2),
            "detection_time_ms": round(self.get_average_processing_time("detection"), 2),
            "classification_time_ms": round(self.get_average_processing_time("classification"), 2),
            "action_time_ms": round(self.get_average_processing_time("action"), 2),
            "total_time_ms": round(self.get_average_processing_time("total"), 2),
        }
    
    def is_performance_acceptable(self) -> bool:
        """Check if performance meets targets"""
        from config import TARGET_LATENCY_MS, MIN_ACCEPTABLE_FPS
        
        avg_latency = self.get_average_latency()
        current_fps = self.fps_counter.get_fps()
        
        return avg_latency < TARGET_LATENCY_MS and current_fps >= MIN_ACCEPTABLE_FPS
    
    def reset(self) -> None:
        """Reset all metrics"""
        self.fps_counter.reset()
        self.latencies.clear()
        for key in self.processing_times:
            self.processing_times[key].clear()
