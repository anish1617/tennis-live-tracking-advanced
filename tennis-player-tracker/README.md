# Tennis Player Tracker

This project is a computer vision system designed to track a tennis player's movement from video files using OpenCV and the Ultralytics YOLO model for player detection.

## Overview

The Tennis Player Tracker utilizes advanced computer vision techniques to analyze tennis match videos, detect player movements, and visualize tracking results. The system is built using Python and leverages popular libraries such as OpenCV and YOLO for efficient processing and detection.

## Project Structure

```
tennis-player-tracker/
├── src/                        # Source code directory
│   ├── main.py                # Entry point of the application
│   ├── tracker/               # Module for player detection and tracking
│   │   ├── __init__.py       # Package initialization
│   │   └── player_detector.py # Contains PlayerDetector class
│   └── utils/                 # Utility functions for video processing
│       ├── __init__.py       # Package initialization
│       └── video_processor.py # Functions for reading and saving videos
├── data/                      # Data storage directory
│   ├── input/                # Directory for input video files
│   │   └── tennis_video.mp4  # Place your tennis video here
│   ├── output/               # Directory for output video files
│   │   └── tracked_tennis_video.mp4  # Generated output video
│   └── models/               # Directory for YOLO model files
│       ├── yolov8n.pt       # Nano model (fastest, less accurate)
│       ├── yolov8s.pt       # Small model (balanced)
│       ├── yolov8m.pt       # Medium model (good accuracy)
│       ├── yolov8l.pt       # Large model (high accuracy)
│       └── yolov8x.pt       # Extra large model (highest accuracy, slowest)
├── config/                   # Configuration files directory
│   └── model_config.yaml    # Model settings and parameters
├── requirements.txt          # Required Python libraries
└── README.md                # Project documentation
```

## Model Configuration

### Model Files Location
- **Where to put models**: All YOLO model files should be placed in the `data/models/` directory
- **Auto-download**: If no model exists in `data/models/`, the system will automatically download the specified model to this location on first run
- **Model options**: Choose from different YOLO models based on your needs:
  - `yolov8n.pt` - Fastest processing, lower accuracy (recommended for testing)
  - `yolov8s.pt` - Good balance of speed and accuracy
  - `yolov8m.pt` - Medium accuracy and speed
  - `yolov8l.pt` - High accuracy, slower processing
  - `yolov8x.pt` - Highest accuracy, slowest processing

### Configuration Files
- **Model settings**: Edit `config/model_config.yaml` to customize:
  - Which YOLO model to use
  - Detection confidence threshold
  - Tracking parameters
  - Output video settings

Example `config/model_config.yaml`:
```yaml
# Model configuration
model:
  name: "yolov8n.pt"           # Model file name
  path: "data/models/"         # Model directory path
  confidence: 0.5              # Detection confidence threshold (0.0-1.0)
  
# Tracking settings
tracking:
  persist: true                # Maintain tracking across frames
  classes: [0]                # Object classes to track (0 = person)
  
# Video output settings
output:
  format: "mp4v"              # Video codec
  show_confidence: true        # Show confidence scores on bounding boxes
  show_track_id: true         # Show tracking IDs on bounding boxes
```

## Setup Instructions

1. **Create required directories:**
   ```bash
   mkdir -p data/input data/output data/models config
   ```

2. **Install the required libraries:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Place your tennis video:**
   - Put your tennis video file in `data/input/` directory
   - Name it `tennis_video.mp4` or update the path in `config/model_config.yaml`

4. **Optional - Download models manually:**
   ```bash
   # The system will auto-download, but you can pre-download:
   # Place any of these YOLO models in data/models/:
   # - yolov8n.pt (recommended for beginners)
   # - yolov8s.pt, yolov8m.pt, yolov8l.pt, yolov8x.pt
   ```

## Usage

To run the tennis player tracker:

```bash
python src/main.py
```

The system will:
1. 🎥 Load the video from `data/input/tennis_video.mp4`
2. 🤖 Load the YOLO model from `data/models/` (auto-downloads if missing)
3. ⚙️ Apply configuration settings from `config/model_config.yaml`
4. 🔍 Apply YOLO-based player detection and tracking
5. 📹 Save the output video with tracking annotations to `data/output/tracked_tennis_video.mp4`

## Features

- ✅ Automatic player detection using YOLOv8
- ✅ Multi-player tracking with unique IDs
- ✅ Bounding box visualization with confidence scores
- ✅ Progress tracking during processing
- ✅ Automatic directory creation
- ✅ Configurable model selection and parameters
- ✅ Automatic model downloading

## Requirements

- Python 3.7+
- OpenCV
- Ultralytics YOLO
- PyYAML (for configuration files)

## Directory Setup Commands

Run these commands to create the proper directory structure:

```bash
# Create all required directories
mkdir -p data/input data/output data/models config

# Make sure you're in the project root directory
cd tennis-player-tracker

# Install dependencies
pip install -r requirements.txt
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.