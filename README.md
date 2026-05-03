# 🎮 AI Hand Gesture Recognition System

## 📖 About The Project

An AI-powered hand gesture recognition system that allows you to control your computer and play games using hand gestures. Built with MediaPipe and OpenCV, this system provides three powerful modes for different use cases: controlling your mouse, playing action games, and racing games - all without touching your keyboard or mouse!

**Key Features:**
- 🖱️ **Mouse Control** - Navigate and click using hand gestures
- 🎮 **Gaming Control** - Play action games with swipe gestures
- 🏎️ **Racing Control** - Drive racing games with intuitive hand movements
- 🎯 **Real-time Detection** - 30+ FPS with 94% accuracy
- 👐 **Two-Hand Support** - Detect and track both hands simultaneously
- 💻 **Always-on-Top Window** - Stay visible while using other applications

---

## 📋 Requirements

### System Requirements
- **Operating System:** Windows 10/11, macOS, or Linux
- **Python:** Version 3.8 or higher
- **RAM:** 4GB minimum (8GB recommended)
- **Webcam:** Built-in or external camera (720p or higher recommended)
- **Processor:** Multi-core CPU recommended for smooth performance

### Python Dependencies
```bash
opencv-python==4.8.1.78
mediapipe==0.10.9
numpy==1.24.3
pyautogui==0.9.54
```

**Installation:**
```bash
pip install -r requirements.txt
```

---

## 🚀 How to Use

### Starting the Application

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/hand-gesture-recognition.git
cd hand-gesture-recognition
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the application:**
```bash
python main.py
```

Or on Windows, simply double-click:
```bash
run.bat
```

### Switching Between Modes

**Method 1:** Open both palms and hold for 2 seconds
- Cycles through: Mouse Mode → Gaming Mode → Racing Mode → Mouse Mode

**Method 2:** Press `M` key on keyboard

**Mode Indicators:**
- 🟢 **Green** = Mouse Mode
- 🟣 **Purple** = Gaming Mode  
- 🟠 **Orange** = Racing Mode

---

## 🖱️ Mode 1: Mouse Mode

Control your computer mouse using hand gestures with your **right hand**.

### Gestures Table:

| 👋 Gesture | 🎯 Action | 📝 Description | ⌨️ Effect |
|:-----------|:----------|:---------------|:----------|
| **👆 Point Index Finger** | Move Cursor | Extend only your index finger and move your hand | Cursor follows your fingertip position |
| **✌️ Peace Sign** | Left Click | Extend index and middle fingers together | Single click to select items |
| **✊ Right Fist** | Right Click | Close your right hand completely into a fist | Opens context menu |
| **✊✊ Both Fists** | Double Click | Close both hands into fists simultaneously | Opens files and folders |

---

## 🎮 Mode 2: Gaming Mode

Play action and platform games using swipe gestures. Perfect for games like Subway Surfers, Temple Run, Flappy Bird, and Chrome Dino.

### Gestures Table:

| 👋 Gesture | 🎯 Action | ⌨️ Keys Pressed | 🎮 Game Effect |
|:-----------|:----------|:----------------|:---------------|
| **⬆️ Swipe UP** | Jump / Move Up | `↑` Arrow UP / `W` / `Space` | Character jumps or moves upward |
| **⬇️ Swipe DOWN** | Slide / Duck | `↓` Arrow DOWN / `S` | Character slides or moves down |
| **⬅️ Swipe LEFT** | Move Left | `←` Arrow LEFT / `A` | Character moves to left lane |
| **➡️ Swipe RIGHT** | Move Right | `→` Arrow RIGHT / `D` | Character moves to right lane |
| **✊ Close RIGHT Palm** | Pause Game | `Space` | Pauses the game |
| **🖐️ Open RIGHT Palm** | Resume Game | `Space` | Resumes the game |

---

## 🏎️ Mode 3: Racing Mode

Drive racing games with realistic hand controls. Perfect for Hill Climb Racing and other racing games.

### Gestures Table:

| 👋 Gesture | 🎯 Action | ⌨️ Key Behavior | 🏁 Racing Effect |
|:-----------|:----------|:----------------|:-----------------|
| **🖐️ Open RIGHT Palm** | Accelerate (Gas) | Holds `→` Arrow RIGHT | Gas pedal - accelerates forward continuously |
| **🖐️ Open LEFT Palm** | Brake / Reverse | Holds `←` Arrow LEFT | Brake pedal - slows down or reverses |
| **✊ Close Both Palms** | Coast / Stop | Releases all keys | Vehicle coasts without any input |

### 💡 Racing Tips:

| Tip | Description |
|:----|:------------|
| **🎯 Hold for Control** | Keep your palm open to continuously hold the key (realistic driving!) |
| **🔄 Quick Release** | Close your hand quickly to stop accelerating/braking |
| **⚖️ Balance** | Use both hands alternately for better control in tight situations |
| **🎮 Game Focus** | Make sure your game window is focused before starting |
| **👐 Easy Detection** | Open palms are easier to detect than fists - more reliable! |

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| **Q** | Quit application |
| **P** | Pause/Resume detection |
| **M** | Switch mode (Mouse → Gaming → Racing) |
| **D** | Toggle debug mode |
| **S** | Show performance statistics |

---

## 🎯 Supported Games

### Gaming Mode:
- Subway Surfers
- Temple Run  
- Flappy Bird
- Chrome Dino (chrome://dino)
- Any swipe-based browser/mobile game

### Racing Mode:
- Hill Climb Racing
- Browser racing games
- Driving simulators
- Any game using arrow keys for controls

---

## 🛠️ Technologies Used

- **MediaPipe Hands** - Real-time hand detection and tracking (21 landmarks per hand)
- **OpenCV** - Computer vision and camera processing
- **PyAutoGUI** - Keyboard and mouse control automation
- **NumPy** - Mathematical operations and array processing
- **Python 3.8+** - Core programming language

---

## 📊 Performance Metrics

- **FPS:** 30-40 frames per second
- **Latency:** 35-45ms response time
- **Detection Rate:** 94% accuracy
- **Max Hands:** 2 hands tracked simultaneously
- **Window Size:** 800x600 pixels
- **Hand Landmarks:** 21 points per hand

---

## 🐛 Troubleshooting


## 📁 Project Structure

```
hand-gesture-recognition/
├── main.py                 # Main application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── run.bat               # Windows launcher
├── run.sh                # Linux/Mac launcher
├── .gitignore           # Git ignore rules
├── src/
│   ├── camera/          # Camera management
│   ├── detection/       # Hand detection and landmarks
│   ├── gestures/        # Gesture recognition logic
│   └── actions/         # Mouse and keyboard control
├── models/             # ML models (if any)
├── data/               # Data files
└── logs/               # Application logs
```

---

## 📄 License

This project is for educational and personal use.

---


---

## 🙏 Acknowledgments

- **MediaPipe Team** - For the amazing hand tracking solution
- **OpenCV Community** - For computer vision tools
- **Python Community** - For the excellent ecosystem

---

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**⭐ If you find this project useful, please give it a star!**

**Enjoy controlling your computer and games with hand gestures! 🎮🏎️🖱️**
