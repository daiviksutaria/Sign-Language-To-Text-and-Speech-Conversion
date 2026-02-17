# Sign Language to Text and Speech Conversion - Web Application

## 🌟 Overview
This web application converts American Sign Language (ASL) gestures into text and speech in real-time using a Convolutional Neural Network (CNN) model. The application provides a modern web interface that replaces the original tkinter GUI while maintaining all core functionality.

## 🚀 Features

### Core Functionality
- **Real-time ASL Recognition**: Live camera feed with instant gesture recognition
- **Complete A-Z Alphabet Support**: Recognizes all 26 ASL alphabet letters
- **Advanced Gesture Classification**: Uses CNN model with 8-group classification system
- **Hand Skeleton Visualization**: Visual representation of detected hand landmarks
- **Text-to-Speech**: Built-in speech synthesis for recognized text
- **Smart Word Suggestions**: Automatic spelling correction using English dictionary
- **Sentence Building**: Accumulates letters into words and sentences

### Web Interface Features
- **Modern Responsive Design**: Professional UI that works on all devices
- **Live Camera Feed**: Real-time video streaming from webcam
- **Interactive Controls**: Speak, Clear, and Word Suggestion buttons
- **Status Indicators**: Live connection and hand detection status
- **Mobile Friendly**: Optimized for desktop, tablet, and mobile viewing

### Special Gestures
- **Space Gesture**: Add spaces between words
- **Next Gesture**: Confirm and add previous character
- **Backspace Gesture**: Delete last character

## 🛠️ Technical Stack

### Backend
- **Flask**: Web framework for API endpoints
- **TensorFlow/Keras**: CNN model for gesture recognition
- **OpenCV**: Computer vision and image processing
- **CVZone**: Hand tracking and landmark detection
- **PyTTSx3**: Text-to-speech conversion
- **PyEnchant**: Dictionary and spelling suggestions

### Frontend
- **HTML5/CSS3**: Modern responsive web interface
- **JavaScript**: Real-time API communication and UI updates
- **WebRTC**: Camera access and video streaming

## 📁 Project Structure
```
├── app.py                      # Flask web application
├── final_pred.py              # Original tkinter application
├── cnn8grps_rad1_model.h5     # Trained CNN model
├── white.jpg                  # White background for hand processing
├── templates/
│   └── index.html             # Web interface template
└── AtoZ_3.1/                  # Training dataset (A-Z folders)
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- Webcam/Camera
- Modern web browser

### Installation Steps
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Sign-Language-To-Text-and-Speech-Conversion-master
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install flask tensorflow opencv-python cvzone pyttsx3 pyenchant numpy pillow
   ```

4. **Run the web application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## 🎯 How to Use

### Getting Started
1. **Launch Application**: Run `python app.py` and open `http://127.0.0.1:5000`
2. **Allow Camera Access**: Grant camera permissions when prompted
3. **Position Hand**: Place your hand in front of the camera
4. **Make Gestures**: Perform ASL alphabet gestures

### Using the Interface
1. **Live Feed**: View real-time camera feed on the left
2. **Hand Analysis**: See hand skeleton visualization on the right
3. **Current Character**: Monitor currently recognized character
4. **Sentence Display**: View accumulated text as you sign
5. **Word Suggestions**: Click suggestion buttons to correct words
6. **Controls**: Use Speak button for audio output, Clear to reset

### Tips for Best Results
- **Good Lighting**: Ensure adequate lighting for hand detection
- **Clear Background**: Use plain background for better recognition
- **Steady Gestures**: Hold gestures clearly for 1-2 seconds
- **Camera Distance**: Position hand 12-18 inches from camera
- **Hand Positioning**: Keep entire hand visible in frame

## 🎨 API Endpoints

### `/` (GET)
Returns the main web interface

### `/video_feed` (GET)
Streams live camera feed for web display

### `/predict` (POST)
Returns current prediction results:
```json
{
  "current_symbol": "A",
  "sentence": "HELLO WORLD",
  "word1": "HELLO",
  "word2": "HALO",
  "word3": "HELP",
  "word4": "HELD",
  "hand_detected": true,
  "hand_sketch": "base64_image_data"
}
```

### `/speak` (POST)
Converts text to speech:
```json
{
  "text": "Hello World"
}
```

### `/clear` (POST)
Clears current sentence

### `/select_word` (POST)
Replaces current word with suggestion:
```json
{
  "suggestion": "HELLO"
}
```

## 🧠 Model Architecture

### CNN Model Details
- **Input**: 400x400x3 hand gesture images
- **Architecture**: 8-group classification system
- **Groups**: [AEMNST], [BDFIKLRUVW], [CO], [GH], [L], [PQZ], [X], [YJ]
- **Output**: 26 alphabet characters + special gestures

### Prediction Pipeline
1. **Hand Detection**: CVZone MediaPipe hand tracking
2. **Preprocessing**: Extract hand region, normalize to 400x400
3. **Feature Extraction**: CNN processes hand landmarks
4. **Classification**: 8-group hierarchical classification
5. **Post-processing**: Apply gesture-specific rules
6. **Character Recognition**: Map to final alphabet character

## 🔧 Configuration

### Camera Settings
- Default camera index: 0
- Resolution: Auto-detected
- Frame rate: ~30 FPS

### Model Settings
- Confidence threshold: 30 consecutive predictions
- Hand detection confidence: 0.5
- Landmark tracking confidence: 0.5

### Speech Settings
- Engine: System default TTS
- Rate: 100 words per minute
- Voice: System default voice

## 🎯 Performance Optimization

### Real-time Performance
- **Prediction Throttling**: 100ms intervals
- **Frame Processing**: Optimized OpenCV operations
- **Memory Management**: Efficient image handling
- **Background Processing**: Threaded speech synthesis

### Web Performance
- **Async API Calls**: Non-blocking frontend requests
- **Image Compression**: Optimized base64 encoding
- **Responsive Design**: Mobile-optimized CSS
- **Error Handling**: Graceful degradation

## 🐛 Troubleshooting

### Common Issues

**Camera Not Working**
- Check camera permissions in browser
- Try different camera index in code
- Ensure camera is not used by other applications

**Poor Recognition Accuracy**
- Improve lighting conditions
- Use plain background
- Hold gestures steadily
- Check hand positioning

**Web Interface Not Loading**
- Verify Flask server is running
- Check port 5000 availability
- Clear browser cache
- Try incognito/private mode

**Speech Not Working**
- Check system audio settings
- Verify TTS engine installation
- Try different speech engine

## 🤝 Contributing
1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📝 License
This project is for educational purposes. Please cite appropriately if used in research.

## 🎉 Presentation Ready!
This web application is perfect for final presentations:
- **Professional Interface**: Modern, polished design
- **Live Demonstration**: Real-time recognition impressive for audiences
- **Cross-platform**: Works on any device with camera and browser
- **Easy Setup**: No installation required for viewers
- **Interactive**: Audience can try it themselves

## 📚 References
- MediaPipe Hand Tracking
- TensorFlow/Keras Documentation
- Flask Web Framework
- OpenCV Computer Vision
- American Sign Language Alphabet

---
*Ready for deployment and presentation! 🚀*