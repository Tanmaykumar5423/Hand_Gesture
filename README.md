# Hand Gesture Scroll

This project uses OpenCV and MediaPipe to detect hand gestures and trigger basic desktop actions.

Current gesture mapping:

- **Thumbs up**: Scroll up
- **Thumbs down**: Scroll down
- **Three fingers up**: Volume up
- **Four fingers up**: Volume down
- **Victory sign**: Alt+Tab window switch

## Project Structure

```
hand-gesture-scroll
├── src
│   ├── main.py               # Entry point of the application
│   ├── gesture_detector.py    # Contains the GestureDetector class for hand gesture detection
│   └── utils
│       └── camera.py         # Utility functions for camera operations
├── tests
│   └── test_gesture_detector.py # Unit tests for the GestureDetector class
├── requirements.txt          # Project dependencies
├── .gitignore                # Files and directories to ignore in Git
└── README.md                 # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd hand-gesture-scroll
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python src/main.py
   ```

If you are on Windows and want the exact interpreter used by this workspace, run:

```
C:/Users/dell/AppData/Local/Programs/Python/Python312/python.exe src/main.py
```

## Usage

- Ensure your camera is connected and accessible.
- Keep your hand centered in the camera view for the most reliable detection.
- The app sends keyboard and scroll events to the active window, so keep the target app focused.
- Good lighting and a plain background improve detection quality.

## Notes

- The app runs in a continuous loop until you press `q` or close the window.
- The hand model is downloaded automatically into `models/hand_landmarker.task` the first time you run the app.

## Dependencies

- OpenCV
- NumPy
- MediaPipe
- PyAutoGUI

## License

This project is licensed under the MIT License - see the LICENSE file for details.