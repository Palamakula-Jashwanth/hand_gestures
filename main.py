"""
AI-Powered Multi-Purpose Hand Gesture Recognition System
Main Application Entry Point

Author: Advanced AI System
Version: 1.0.0
Description: Production-grade gesture recognition system for human-computer interaction

Features:
- Virtual Mouse Control
- Volume/Brightness Control
- Presentation Control
- Calculator Input
- System Commands
- Real-time ML-based gesture classification
"""

import sys
import cv2
import time
import numpy as np
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from config import config, GestureTypes, OperationModes
from src.camera.camera_manager import CameraManager
from src.camera.fps_counter import PerformanceMonitor
from src.detection.hand_detector import HandDetector
from src.detection.landmark_extractor import LandmarkExtractor
from src.detection.feature_engineer import FeatureEngineer
from src.actions.virtual_mouse import VirtualMouse
from src.gestures.advanced_gestures import AdvancedGestureRecognizer
from src.actions.gaming_control import GamingControl


class GestureRecognitionSystem:
    """
    Main application class for gesture recognition system
    Orchestrates all modules and manages application lifecycle
    """
    
    def __init__(self):
        """Initialize the gesture recognition system"""
        print("="*70)
        print("🚀 AI-POWERED HAND GESTURE RECOGNITION SYSTEM")
        print("="*70)
        print("Initializing system components...")
        
        # Core components
        self.camera = CameraManager()
        self.hand_detector = HandDetector()
        self.landmark_extractor = LandmarkExtractor()
        self.feature_engineer = FeatureEngineer()
        self.performance_monitor = PerformanceMonitor()
        
        # Advanced gesture recognition
        self.advanced_gestures = AdvancedGestureRecognizer()
        
        # Action modules
        self.virtual_mouse = VirtualMouse()
        self.gaming_control = GamingControl()
        
        # State
        self.is_running = False
        self.current_mode = OperationModes.MOUSE_MODE  # Start with mouse mode
        self.paused = False
        
        # Racing mode state
        self.is_accelerating = False
        self.is_braking = False
        
        # Gesture state
        self.prev_gesture = None
        self.gesture_hold_count = 0
        self.gesture_hold_threshold = 2  # Frames to confirm gesture (reduced for faster response)
        
        # Click state tracking
        self.last_click_gesture = None
        self.click_executed = False
        
        # Gaming state
        self.last_swipe_time = 0
        self.swipe_cooldown = 0.2  # Reduced for faster gaming response (was 0.3)
        self.palm_state = None  # Track palm open/close for pause
        
        # Statistics
        self.total_frames_processed = 0
        self.gestures_detected = 0
        
        print("✓ All components initialized successfully")
        print("="*70)
    
    def start(self) -> bool:
        """
        Start the gesture recognition system
        Returns: True if successful
        """
        print("\n🎬 Starting system...")
        
        # Start camera
        if not self.camera.start():
            print("❌ Failed to start camera")
            return False
        
        # Wait for camera to warm up
        time.sleep(1.0)
        
        self.is_running = True
        print("✓ System started successfully")
        print("\n" + "="*70)
        print("CONTROLS:")
        print("  Q - Quit application")
        print("  P - Pause/Resume detection")
        print("  M - Switch mode manually")
        print("  D - Toggle debug mode")
        print("  S - Show statistics")
        print("\n💡 TIP: Camera window stays at top-right corner for easy navigation!")
        print("         You can see your hands while using other applications.")
        print("\nGESTURES:")
        print("  Both Palms Open - Switch between Mouse/Gaming/Racing Modes")
        print("\nMOUSE MODE (Right Hand):")
        print("  Index Pointing - Move cursor")
        print("  Right Fist (Close right palm) - Right click")
        print("  Peace Sign (Index + Middle) - Left click")
        print("  Both Fists (Close both palms) - Double click (open app)")
        print("\nGAMING MODE (Flexible - Works with all games):")
        print("  Index Swipe UP - Jump/Move up (Arrow UP / W / Space)")
        print("  Index Swipe DOWN - Slide/Move down (Arrow DOWN / S)")
        print("  Index Swipe LEFT - Move left (Arrow LEFT / A)")
        print("  Index Swipe RIGHT - Move right (Arrow RIGHT / D)")
        print("  Close RIGHT Palm - Pause game (Space)")
        print("  Open RIGHT Palm - Resume game (Space)")
        print("\nRACING MODE (For racing games like Hill Climb):")
        print("  Open RIGHT Palm - Accelerate (hold RIGHT arrow)")
        print("  Open LEFT Palm - Brake/Reverse (hold LEFT arrow)")
        print("  Close both palms - Coast/Stop")
        print("="*70 + "\n")
        
        return True
    
    def run(self) -> None:
        """
        Main application loop
        Time Complexity: O(∞) - continuous loop
        """
        if not self.start():
            return
        
        # Create named window and position it at right corner
        window_name = config.camera.window_name
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        
        # Set window to stay on top (always visible)
        cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
        
        # Resize window to medium size
        cv2.resizeWindow(window_name, config.camera.window_width, config.camera.window_height)
        
        # Position window at top-right corner
        # Get screen resolution (approximate - works on most systems)
        try:
            import tkinter as tk
            root = tk.Tk()
            screen_width = root.winfo_screenwidth()
            root.destroy()
            
            # Calculate position for right corner
            window_x = screen_width - config.camera.window_width - 20  # 20px margin
            window_y = config.camera.window_position_y
            
            cv2.moveWindow(window_name, window_x, window_y)
            print(f"✓ Window positioned at top-right corner ({window_x}, {window_y})")
            print(f"✓ Window set to ALWAYS ON TOP for easy navigation")
        except:
            # If positioning fails, continue anyway
            print("⚠️  Could not position window automatically")
        
        try:
            while self.is_running:
                loop_start_time = time.time()
                
                # Read frame from camera
                ret, frame = self.camera.read()
                if not ret or frame is None:
                    continue
                
                # Update FPS
                self.performance_monitor.update_fps()
                
                # Process frame if not paused
                if not self.paused:
                    frame = self.process_frame(frame)
                
                # Draw UI overlay
                frame = self.draw_ui(frame)
                
                # Display frame in positioned window
                cv2.imshow(window_name, frame)
                
                # Calculate latency
                loop_time = (time.time() - loop_start_time) * 1000
                self.performance_monitor.add_latency(loop_time)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                self.handle_keyboard(key)
                
                self.total_frames_processed += 1
        
        except KeyboardInterrupt:
            print("\n⚠️  Interrupted by user")
        
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            self.stop()
    
    def process_frame(self, frame: np.ndarray) -> np.ndarray:
        """
        Process single frame for gesture detection
        Time Complexity: O(n) where n=number of hands
        """
        detection_start = time.time()
        
        # Detect hands
        hands_data = self.hand_detector.detect(frame)
        
        detection_time = (time.time() - detection_start) * 1000
        self.performance_monitor.add_processing_time("detection", detection_time)
        
        if not hands_data:
            # No hands detected - reset states
            self.virtual_mouse.reset_smoothing()
            self.advanced_gestures.reset_history()
            return frame
        
        classification_start = time.time()
        
        # PRIORITY 1: Check for mode switch gesture (both palms open)
        if self.advanced_gestures.detect_both_palms_open(hands_data):
            self._switch_mode()
            self.gestures_detected += 1
        
        # PRIORITY 2: Process based on current mode
        if self.current_mode == OperationModes.MOUSE_MODE:
            self._handle_mouse_mode(hands_data)
        elif self.current_mode == OperationModes.GAMING_MODE:
            self._handle_gaming_mode(hands_data)
        elif self.current_mode == OperationModes.RACING_MODE:
            self._handle_racing_mode(hands_data)
        
        classification_time = (time.time() - classification_start) * 1000
        self.performance_monitor.add_processing_time("classification", classification_time)
        
        # Draw hand landmarks
        frame = self.hand_detector.draw_landmarks(frame, hands_data)
        
        return frame
    
    def _switch_mode(self) -> None:
        """
        Switch between Mouse Mode, Gaming Mode, and Racing Mode
        Time Complexity: O(1)
        """
        if self.current_mode == OperationModes.MOUSE_MODE:
            self.current_mode = OperationModes.GAMING_MODE
            print("\n🎮 Switched to GAMING MODE")
            print("   Use index finger swipes to control game")
            print("   Open/close palm to pause/resume\n")
        elif self.current_mode == OperationModes.GAMING_MODE:
            self.current_mode = OperationModes.RACING_MODE
            print("\n🏎️  Switched to RACING MODE")
            print("   Open RIGHT palm = Accelerate (gas)")
            print("   Open LEFT palm = Brake/Reverse")
            print("   Close palms = Coast/Stop\n")
        else:
            self.current_mode = OperationModes.MOUSE_MODE
            print("\n🖱️  Switched to MOUSE MODE")
            print("   Use right hand to control mouse")
            print("   Point both index fingers to double-click\n")
        
        # Reset states
        self.virtual_mouse.reset_smoothing()
        self.advanced_gestures.reset_history()
        self.gesture_hold_count = 0
        self.is_accelerating = False
        self.is_braking = False
        self.gaming_control.release_all_keys()
    
    def _handle_mouse_mode(self, hands_data) -> None:
        """
        Handle mouse mode gestures (right hand only)
        Time Complexity: O(n) where n = number of hands
        """
        # PRIORITY 1: Check for double-click gesture (both fists)
        if len(hands_data) >= 2 and self.advanced_gestures.detect_both_fists(hands_data):
            if self.last_click_gesture != "double_click":
                self.virtual_mouse.double_click()
                self.gestures_detected += 1
                self.last_click_gesture = "double_click"
                print("🖱️ Double Click! (Both Fists)")
            return
        
        # Get right hand
        right_hand = self.advanced_gestures.get_right_hand(hands_data)
        
        # If no right hand, return
        if not right_hand:
            self.virtual_mouse.reset_smoothing()
            self.last_click_gesture = None
            return
        
        # Get index fingertip for cursor control
        try:
            index_tip = right_hand.get_landmark_by_name("INDEX_FINGER_TIP")
            
            # Get finger states
            finger_states = self.advanced_gestures._get_finger_states(right_hand)
            num_extended = sum(finger_states)
            
            # PRIORITY 2: POINTING (only index extended) - Move cursor
            if num_extended == 1 and finger_states[1] == 1:
                self.virtual_mouse.move_cursor(index_tip[0], index_tip[1])
                self.gesture_hold_count = 0
                self.last_click_gesture = None
            
            # PRIORITY 3: PEACE sign (index + middle) - Left click
            elif num_extended == 2 and finger_states[1] == 1 and finger_states[2] == 1:
                if self.last_click_gesture != "left_click":
                    self.gesture_hold_count += 1
                    if self.gesture_hold_count >= self.gesture_hold_threshold:
                        self.virtual_mouse.left_click()
                        self.gesture_hold_count = 0
                        self.gestures_detected += 1
                        self.last_click_gesture = "left_click"
                        print("🖱️ Left Click! (Peace Sign)")
            
            # PRIORITY 4: RIGHT FIST (all fingers closed) - Right click
            elif num_extended == 0:  # Complete fist (all fingers closed including thumb)
                if self.last_click_gesture != "right_click":
                    self.gesture_hold_count += 1
                    if self.gesture_hold_count >= self.gesture_hold_threshold:
                        self.virtual_mouse.right_click()
                        self.gesture_hold_count = 0
                        self.gestures_detected += 1
                        self.last_click_gesture = "right_click"
                        print("🖱️ Right Click! (Right Fist)")
            
            else:
                # Reset if no recognized gesture
                self.gesture_hold_count = 0
                self.last_click_gesture = None
        
        except Exception as e:
            self.virtual_mouse.reset_smoothing()
    
    def _handle_gaming_mode(self, hands_data) -> None:
        """
        Handle gaming mode gestures
        Time Complexity: O(n) where n = number of hands
        """
        if not hands_data:
            self.advanced_gestures.reset_history()
            return
        
        # Get right hand for pause/restart control
        right_hand = self.advanced_gestures.get_right_hand(hands_data)
        
        # Use any hand for swipe gestures (prefer right, fallback to first)
        swipe_hand = right_hand if right_hand else hands_data[0]
        
        # Check for RIGHT PALM open/close (pause/resume)
        if right_hand:
            palm_state = self.advanced_gestures.detect_palm_open_close(right_hand)
            
            # Debug: Show palm state
            if config.debug_mode:
                print(f"DEBUG: Right palm state = {palm_state}, Previous = {self.palm_state}")
            
            if palm_state != self.palm_state and palm_state in ["OPEN", "CLOSED"]:
                if palm_state == "CLOSED":
                    # Close right palm = Pause
                    print(f"👋 Right palm CLOSED - Pausing game...")
                    self.gaming_control.pause_game()
                    self.gestures_detected += 1
                elif palm_state == "OPEN":
                    # Open right palm = Resume
                    print(f"👋 Right palm OPEN - Resuming game...")
                    self.gaming_control.resume_game()
                    self.gestures_detected += 1
                self.palm_state = palm_state
        else:
            # Reset palm state if right hand not detected
            self.palm_state = None
        
        # Detect swipe direction for movement
        current_time = time.time()
        if current_time - self.last_swipe_time >= self.swipe_cooldown:
            swipe_direction = self.advanced_gestures.detect_swipe_direction(swipe_hand)
            
            if swipe_direction:
                self.last_swipe_time = current_time
                self.gestures_detected += 1
                
                if swipe_direction == "UP":
                    self.gaming_control.move_up()
                elif swipe_direction == "DOWN":
                    self.gaming_control.move_down()
                elif swipe_direction == "LEFT":
                    self.gaming_control.move_left()
                elif swipe_direction == "RIGHT":
                    self.gaming_control.move_right()
    
    def _handle_racing_mode(self, hands_data) -> None:
        """
        Handle racing mode gestures
        OPEN RIGHT PALM = GAS (accelerate)
        OPEN LEFT PALM = BRAKE (brake/reverse)
        BOTH PALMS CLOSED = STOP/COAST
        Time Complexity: O(n) where n = number of hands
        """
        if not hands_data:
            # No hands detected - release all keys
            if self.is_accelerating:
                self.gaming_control.release_gas()
                self.is_accelerating = False
            if self.is_braking:
                self.gaming_control.release_brake()
                self.is_braking = False
            return
        
        # Get right and left hands
        right_hand = self.advanced_gestures.get_right_hand(hands_data)
        left_hand = self.advanced_gestures.get_left_hand(hands_data)
        
        # OPEN RIGHT PALM = GAS (accelerate)
        if right_hand:
            is_right_open = self.advanced_gestures.is_palm_open(right_hand)
            
            if is_right_open:
                # Right palm open - press gas
                if not self.is_accelerating:
                    self.gaming_control.press_gas()
                    self.is_accelerating = True
                    self.gestures_detected += 1
            else:
                # Right palm closed - release gas
                if self.is_accelerating:
                    self.gaming_control.release_gas()
                    self.is_accelerating = False
        else:
            # No right hand - release gas
            if self.is_accelerating:
                self.gaming_control.release_gas()
                self.is_accelerating = False
        
        # OPEN LEFT PALM = BRAKE (brake/reverse)
        if left_hand:
            is_left_open = self.advanced_gestures.is_palm_open(left_hand)
            
            if is_left_open:
                # Left palm open - press brake
                if not self.is_braking:
                    self.gaming_control.press_brake()
                    self.is_braking = True
                    self.gestures_detected += 1
            else:
                # Left palm closed - release brake
                if self.is_braking:
                    self.gaming_control.release_brake()
                    self.is_braking = False
        else:
            # No left hand - release brake
            if self.is_braking:
                self.gaming_control.release_brake()
                self.is_braking = False
    
    def classify_gesture_simple(self, hand_data) -> str:
        """
        Simple rule-based gesture classification
        Time Complexity: O(1)
        """
        # Extract finger states
        finger_states = self.landmark_extractor.extract_finger_states(hand_data)
        num_extended = sum(finger_states)
        
        # Get thumb and index positions for pinch detection
        try:
            thumb_tip = hand_data.get_landmark_by_name("THUMB_TIP")
            index_tip = hand_data.get_landmark_by_name("INDEX_FINGER_TIP")
            
            # Calculate distance for pinch
            distance = np.sqrt(
                (thumb_tip[0] - index_tip[0])**2 + 
                (thumb_tip[1] - index_tip[1])**2
            )
            
            # PINCH - Thumb and index close together
            if distance < 0.05 and num_extended <= 2:
                return GestureTypes.FIST  # Use FIST for pinch click
        except:
            pass
        
        # Simple rules based on extended fingers
        if num_extended == 0:
            return GestureTypes.FIST
        elif num_extended == 5:
            return GestureTypes.PALM_OPEN
        elif num_extended == 1 and finger_states[1] == 1:  # Only index
            return GestureTypes.POINTING
        elif num_extended == 2 and finger_states[1] == 1 and finger_states[2] == 1:  # Index + Middle
            return GestureTypes.PEACE
        elif num_extended == 1 and finger_states[0] == 1:  # Only thumb
            return GestureTypes.THUMBS_UP
        
        return GestureTypes.NONE
    
    def execute_action(self, gesture: str, hand_data) -> None:
        """
        Execute action based on detected gesture
        Time Complexity: O(1)
        """
        action_start = time.time()
        
        # Virtual Mouse Mode
        if self.current_mode == OperationModes.VIRTUAL_MOUSE:
            self._handle_virtual_mouse(gesture, hand_data)
        
        # Other modes (to be implemented)
        elif self.current_mode == OperationModes.VOLUME_CONTROL:
            pass  # To be implemented
        
        action_time = (time.time() - action_start) * 1000
        self.performance_monitor.add_processing_time("action", action_time)
    
    def _handle_virtual_mouse(self, gesture: str, hand_data) -> None:
        """
        Handle virtual mouse gestures (legacy mode)
        Time Complexity: O(1)
        """
        # Get index fingertip for cursor control
        try:
            index_tip = hand_data.get_landmark_by_name("INDEX_FINGER_TIP")
            
            # POINTING - Move cursor
            if gesture == GestureTypes.POINTING:
                self.virtual_mouse.move_cursor(index_tip[0], index_tip[1])
            
            # PINCH - Left click
            elif gesture == GestureTypes.FIST:
                # Check if it's actually a pinch
                thumb_tip = hand_data.get_landmark_by_name("THUMB_TIP")
                if self.virtual_mouse.is_pinch(thumb_tip, index_tip):
                    # Confirm gesture by holding
                    if self.prev_gesture == gesture:
                        self.gesture_hold_count += 1
                        if self.gesture_hold_count >= self.gesture_hold_threshold:
                            self.virtual_mouse.left_click()
                            self.gesture_hold_count = 0
                    else:
                        self.gesture_hold_count = 0
            
            # PEACE - Right click
            elif gesture == GestureTypes.PEACE:
                if self.prev_gesture == gesture:
                    self.gesture_hold_count += 1
                    if self.gesture_hold_count >= self.gesture_hold_threshold:
                        self.virtual_mouse.right_click()
                        self.gesture_hold_count = 0
                else:
                    self.gesture_hold_count = 0
            
            # FIST - Start drag
            elif gesture == GestureTypes.FIST:
                self.virtual_mouse.start_drag()
            
            # PALM - Stop drag
            elif gesture == GestureTypes.PALM_OPEN:
                self.virtual_mouse.stop_drag()
            
            # Update previous gesture
            self.prev_gesture = gesture
            
        except Exception as e:
            # If landmark extraction fails, reset smoothing
            self.virtual_mouse.reset_smoothing()
    
    def draw_ui(self, frame: np.ndarray) -> np.ndarray:
        """
        Draw compact UI overlay on frame with mode display and side panel
        Time Complexity: O(1)
        """
        h, w = frame.shape[:2]
        
        # Compact semi-transparent overlay at top
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 120), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title - smaller
        cv2.putText(frame, "AI GESTURE CONTROL", (10, 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # FPS
        fps = self.performance_monitor.fps_counter.get_fps()
        fps_color = (0, 255, 0) if fps >= 25 else (0, 165, 255) if fps >= 15 else (0, 0, 255)
        cv2.putText(frame, f"FPS: {fps:.0f}", (10, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, fps_color, 1)
        
        # CURRENT MODE - PROMINENT DISPLAY
        mode_display = self.current_mode.replace('_', ' ').upper()
        if self.current_mode == OperationModes.MOUSE_MODE:
            mode_color = (0, 255, 0)  # Green
        elif self.current_mode == OperationModes.RACING_MODE:
            mode_color = (0, 165, 255)  # Orange
        else:
            mode_color = (255, 100, 255)  # Purple
        
        # Large mode indicator
        cv2.putText(frame, f"MODE: {mode_display}", (10, 80),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, mode_color, 2)
        
        # Mode-specific instructions
        if self.current_mode == OperationModes.MOUSE_MODE:
            cv2.putText(frame, "Point:Move | RightFist:RightClick | Peace:LeftClick", (10, 105),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        elif self.current_mode == OperationModes.RACING_MODE:
            cv2.putText(frame, "OpenRightPalm:Gas | OpenLeftPalm:Brake | CloseBoth:Coast", (10, 105),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        elif self.current_mode == OperationModes.GAMING_MODE:
            cv2.putText(frame, "Swipe: UP/DOWN/LEFT/RIGHT | RightPalm: Pause(Space)/Resume", (10, 105),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        # Status
        status = "PAUSED" if self.paused else "ACTIVE"
        status_color = (0, 0, 255) if self.paused else (0, 255, 0)
        cv2.putText(frame, f"{status}", (w - 150, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, status_color, 1)
        
        # Gestures detected - right side
        cv2.putText(frame, f"Gestures: {self.gestures_detected}", (w - 150, 70),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Latency - right side
        avg_latency = self.performance_monitor.get_average_latency()
        latency_color = (0, 255, 0) if avg_latency < 50 else (0, 165, 255) if avg_latency < 100 else (0, 0, 255)
        cv2.putText(frame, f"{avg_latency:.0f}ms", (w - 150, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, latency_color, 1)
        
        # ===== SIDE PANEL WITH GESTURE GUIDE =====
        panel_width = 280
        panel_x = w - panel_width
        panel_y = 130
        panel_height = h - panel_y - 30
        
        # Dark semi-transparent background for side panel
        overlay_panel = frame.copy()
        cv2.rectangle(overlay_panel, (panel_x, panel_y), (w, panel_y + panel_height), (20, 20, 20), -1)
        cv2.addWeighted(overlay_panel, 0.85, frame, 0.15, 0, frame)
        
        # Panel border
        cv2.rectangle(frame, (panel_x, panel_y), (w-5, panel_y + panel_height), (100, 100, 100), 2)
        
        # Panel title
        title_y = panel_y + 25
        cv2.putText(frame, "GESTURE GUIDE", (panel_x + 10, title_y),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Current mode indicator in panel
        cv2.putText(frame, f"[{mode_display}]", (panel_x + 10, title_y + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, mode_color, 1)
        
        # Gesture instructions based on mode
        text_y = title_y + 55
        line_height = 22
        font_scale = 0.4
        text_color = (220, 220, 220)  # Light gray text
        
        if self.current_mode == OperationModes.MOUSE_MODE:
            # Mouse Mode gestures
            gestures = [
                ("CURSOR CONTROL:", (0, 255, 255)),
                ("  Point index finger", text_color),
                ("  -> Move cursor", text_color),
                ("", text_color),
                ("LEFT CLICK:", (0, 255, 255)),
                ("  Peace sign (index+middle)", text_color),
                ("  -> Click items", text_color),
                ("", text_color),
                ("RIGHT CLICK:", (0, 255, 255)),
                ("  Close right palm (fist)", text_color),
                ("  -> Context menu", text_color),
                ("", text_color),
                ("DOUBLE CLICK:", (0, 255, 255)),
                ("  Close both palms (fists)", text_color),
                ("  -> Open apps/folders", text_color),
                ("", text_color),
                ("SWITCH MODE:", (255, 100, 255)),
                ("  Both palms open", text_color),
            ]
        elif self.current_mode == OperationModes.RACING_MODE:
            # Racing Mode gestures
            gestures = [
                ("RACING CONTROLS:", (0, 255, 255)),
                ("", text_color),
                ("ACCELERATE (GAS):", (0, 255, 0)),
                ("  Open RIGHT palm", text_color),
                ("  -> Hold to accelerate", text_color),
                ("  -> Close to stop", text_color),
                ("", text_color),
                ("BRAKE/REVERSE:", (0, 0, 255)),
                ("  Open LEFT palm", text_color),
                ("  -> Hold to brake", text_color),
                ("  -> Close to stop", text_color),
                ("", text_color),
                ("COAST/STOP:", (255, 255, 0)),
                ("  Close both palms", text_color),
                ("  -> Release all keys", text_color),
                ("", text_color),
                ("SWITCH MODE:", (255, 100, 255)),
                ("  Both palms open (hold)", text_color),
            ]
        else:  # Gaming Mode
            gestures = [
                ("MOVEMENT:", (0, 255, 255)),
                ("  Swipe UP", text_color),
                ("  -> Jump / Move up", text_color),
                ("", text_color),
                ("  Swipe DOWN", text_color),
                ("  -> Slide / Move down", text_color),
                ("", text_color),
                ("  Swipe LEFT", text_color),
                ("  -> Move left lane", text_color),
                ("", text_color),
                ("  Swipe RIGHT", text_color),
                ("  -> Move right lane", text_color),
                ("", text_color),
                ("GAME CONTROL:", (0, 255, 255)),
                ("  Close RIGHT palm", text_color),
                ("  -> Pause game", text_color),
                ("  Open RIGHT palm", text_color),
                ("  -> Resume game", text_color),
                ("", text_color),
                ("SWITCH MODE:", (0, 255, 0)),
                ("  Both palms open", text_color),
            ]
        
        # Draw gesture instructions
        for i, (text, color) in enumerate(gestures):
            y_pos = text_y + (i * line_height)
            if y_pos < panel_y + panel_height - 10:  # Don't overflow panel
                cv2.putText(frame, text, (panel_x + 15, y_pos),
                           cv2.FONT_HERSHEY_SIMPLEX, font_scale, color, 1)
        
        # Controls hint - bottom
        cv2.putText(frame, "Q:Quit | P:Pause | M:Switch Mode | Window: Always On Top", (10, h - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        return frame
    
    def handle_keyboard(self, key: int) -> None:
        """
        Handle keyboard input
        Time Complexity: O(1)
        """
        if key == ord('q') or key == ord('Q'):
            print("\n👋 Quitting application...")
            self.is_running = False
        
        elif key == ord('p') or key == ord('P'):
            self.paused = not self.paused
            status = "PAUSED" if self.paused else "RESUMED"
            print(f"⏸️  System {status}")
        
        elif key == ord('m') or key == ord('M'):
            # Cycle through Mouse Mode -> Gaming Mode -> Racing Mode
            self._switch_mode()
        
        elif key == ord('d') or key == ord('D'):
            config.debug_mode = not config.debug_mode
            print(f"🐛 Debug mode: {'ON' if config.debug_mode else 'OFF'}")
        
        elif key == ord('s') or key == ord('S'):
            self.print_statistics()
    
    def print_statistics(self) -> None:
        """Print system statistics"""
        print("\n" + "="*70)
        print("📊 SYSTEM STATISTICS")
        print("="*70)
        
        # Performance metrics
        metrics = self.performance_monitor.get_metrics()
        print(f"FPS: {metrics['fps']:.1f} (avg: {metrics['average_fps']:.1f})")
        print(f"Latency: {metrics['average_latency_ms']:.1f}ms (max: {metrics['max_latency_ms']:.1f}ms)")
        print(f"Detection Time: {metrics['detection_time_ms']:.1f}ms")
        print(f"Classification Time: {metrics['classification_time_ms']:.1f}ms")
        
        # Detection statistics
        det_stats = self.hand_detector.get_statistics()
        print(f"Detection Rate: {det_stats['detection_rate']*100:.1f}%")
        
        # General statistics
        print(f"Total Frames: {self.total_frames_processed}")
        print(f"Gestures Detected: {self.gestures_detected}")
        
        print("="*70 + "\n")
    
    def stop(self) -> None:
        """
        Stop the gesture recognition system
        Time Complexity: O(1)
        """
        print("\n🛑 Stopping system...")
        
        self.is_running = False
        
        # Stop camera
        self.camera.stop()
        
        # Close detector
        self.hand_detector.close()
        
        # Close windows
        cv2.destroyAllWindows()
        
        # Print final statistics
        self.print_statistics()
        
        print("✓ System stopped successfully")
        print("="*70)


def main():
    """Main entry point"""
    try:
        # Create and run system
        system = GestureRecognitionSystem()
        system.run()
    
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
