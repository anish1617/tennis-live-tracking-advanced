import cv2
import os

class VideoProcessor:
    """
    A class for processing video files and applying player tracking
    """
    
    def __init__(self):
        """
        Initialize the video processor
        """
        self.debug_mode = True  # Enable debug output
    
    def process_video(self, input_path, output_path, detector):
        """
        Process a video file and apply player tracking
        
        Args:
            input_path (str): Path to input video file
            output_path (str): Path to save output video file
            detector: PlayerDetector instance
            
        Returns:
            bool: True if processing was successful, False otherwise
        """
        try:
            # Open the input video
            cap = cv2.VideoCapture(input_path)
            
            if not cap.isOpened():
                print(f"❌ Error: Could not open video file {input_path}")
                print("Please check if the file exists and is a valid video format")
                return False
            
            # Get video properties
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            print(f"📊 Video properties:")
            print(f"   Resolution: {width}x{height}")
            print(f"   FPS: {fps}")
            print(f"   Total frames: {total_frames}")
            print(f"   Duration: {total_frames/fps:.1f} seconds")
            
            # Set up the output video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
            
            if not out.isOpened():
                print(f"❌ Error: Could not create output video file {output_path}")
                cap.release()
                return False
            
            frame_count = 0
            successful_detections = 0
            
            print("\n🎬 Starting video processing...")
            print("🎾 Looking for tennis players with bounding boxes...")
            print("=" * 50)
            
            # Process each frame
            while cap.isOpened():
                ret, frame = cap.read()
                
                if not ret:
                    print(f"End of video or failed to read frame {frame_count + 1}")
                    break
                
                frame_count += 1
                
                # Apply player detection and tracking
                tracked_frame = detector.detect_and_track(frame)
                
                # Count successful detections
                if len(detector.active_players) > 0:
                    successful_detections += 1
                
                # Write the tracked frame to output video
                out.write(tracked_frame)
                
                # Show progress and debug info
                if frame_count % 30 == 0 or frame_count <= 10:
                    progress = (frame_count / total_frames) * 100
                    active_players = len(detector.active_players)
                    detection_rate = (successful_detections / frame_count) * 100
                    
                    print(f"⏳ Frame {frame_count}/{total_frames} ({progress:.1f}%)")
                    print(f"   Active players: {active_players}")
                    print(f"   Detection rate: {detection_rate:.1f}%")
                    print("-" * 30)
                
                # Optional: Display frame (uncomment for real-time preview)
                # cv2.imshow('Tennis Tracking', tracked_frame)
                # if cv2.waitKey(1) & 0xFF == ord('q'):
                #     break
            
            # Clean up
            cap.release()
            out.release()
            cv2.destroyAllWindows()
            
            # Print final statistics
            self._print_final_stats(frame_count, successful_detections, detector)
            
            return True
            
        except Exception as e:
            print(f"❌ Error during video processing: {str(e)}")
            import traceback
            traceback.print_exc()
            return False
    
    def _print_final_stats(self, total_frames, successful_detections, detector):
        """Print final processing statistics"""
        print("\n" + "=" * 50)
        print("📈 PROCESSING COMPLETE!")
        print("=" * 50)
        print(f"   Total frames processed: {total_frames}")
        print(f"   Frames with detections: {successful_detections}")
        print(f"   Detection success rate: {(successful_detections/total_frames)*100:.1f}%")
        print(f"   Unique players tracked: {len(detector.player_history)}")
        
        if detector.player_history:
            print(f"\n🏃 Player Movement Summary:")
            for player_id, positions in detector.player_history.items():
                if len(positions) > 1:
                    # Calculate total movement
                    total_movement = 0
                    for i in range(1, len(positions)):
                        dx = positions[i][0] - positions[i-1][0]
                        dy = positions[i][1] - positions[i-1][1]
                        movement = (dx**2 + dy**2)**0.5
                        total_movement += movement
                    
                    frames_tracked = len(positions)
                    avg_movement = total_movement / frames_tracked if frames_tracked > 0 else 0
                    
                    print(f"   Player {player_id}:")
                    print(f"     - Tracked for {frames_tracked} frames")
                    print(f"     - Total movement: {total_movement:.1f} pixels")
                    print(f"     - Average movement per frame: {avg_movement:.1f} pixels")
        else:
            print("⚠️  No players were tracked throughout the video")
            print("   This might indicate:")
            print("   - Video quality issues")
            print("   - No people visible in the video")
            print("   - Need to adjust detection thresholds")
        
        print("=" * 50)