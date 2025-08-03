import os
import sys
from pathlib import Path

# Add the src directory to Python path
sys.path.append(str(Path(__file__).parent))

from utils import VideoProcessor
from tracker import PlayerDetector

def main():
    """
    Main function to run the tennis player tracker
    """
    # Define paths
    input_video_path = "data/input/tennis_video.mp4"
    output_video_path = "data/output/tracked_tennis_video.mp4"
    
    # Check if input video exists
    if not os.path.exists(input_video_path):
        print(f"Error: Input video not found at {input_video_path}")
        print("Please place your tennis video in the data/input/ directory")
        return
    
    # Create output directory if it doesn't exist
    os.makedirs("data/output", exist_ok=True)
    
    print("🎾 Initializing Tennis Player Tracker...")
    
    # Initialize components
    detector = PlayerDetector()
    processor = VideoProcessor()
    
    print(f"Processing video: {input_video_path}")
    print(f"Output will be saved to: {output_video_path}")
    
    # Process the video
    success = processor.process_video(
        input_path=input_video_path,
        output_path=output_video_path,
        detector=detector
    )
    
    if success:
        print("✅ Video processing completed successfully!")
        print(f"📹 Tracked video saved to: {output_video_path}")
    else:
        print("❌ Video processing failed!")

if __name__ == "__main__":
    main()