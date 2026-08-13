# Hand Gesture Scroll

This project utilizes OpenCV to detect hand gestures for controlling scrolling actions. The application recognizes specific hand gestures to perform scrolling actions: 

- **Scroll Down**: When a fist is detected (closed hand).
- **Stop Scrolling**: When an open hand is detected.
- **Scroll Up**: When both hands are detected as fists (closed hands).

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

## Usage

- Ensure your camera is connected and accessible.
- Run the application and follow the on-screen instructions to perform gestures.
- Make sure to have good lighting for better gesture detection.

## Dependencies

- OpenCV
- NumPy
- Any other necessary libraries listed in `requirements.txt`.

## License

This project is licensed under the MIT License - see the LICENSE file for details.