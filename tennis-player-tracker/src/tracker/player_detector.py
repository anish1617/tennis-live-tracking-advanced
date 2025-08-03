from ultralytics import YOLO
import cv2
import numpy as np

class PlayerDetector:
    """
    A class for detecting and tracking tennis players in video frames
    with guaranteed bounding box visualization
    """
    
    def __init__(self, model_name='yolov8n.pt'):
        """
        Initialize the player detector with a YOLO model
        
        Args:
            model_name (str): Name of the YOLO model to use
        """
        print(f"🤖 Loading YOLO model: {model_name}")
        self.model = YOLO(model_name)
        print("✅ Model loaded successfully!")
        
        # Tracking configuration
        self.max_players = 2
        self.player_history = {}
        self.active_players = set()
        self.frame_count = 0
        
    def detect_and_track(self, frame):
        """
        Detect and track players with guaranteed bounding boxes
        
        Args:
            frame: Input video frame
            
        Returns:
            annotated_frame: Frame with tracking annotations
        """
        self.frame_count += 1
        
        # Run YOLO detection/tracking
        results = self.model.track(
            frame, 
            persist=True, 
            classes=0,  # person class
            verbose=False,
            conf=0.4    # confidence threshold
        )
        
        # Process results and draw boxes
        annotated_frame = self._draw_tracking_boxes(frame, results[0])
        
        return annotated_frame
    
    def _draw_tracking_boxes(self, frame, results):
        """
        Draw bounding boxes and tracking information on the frame
        """
        # Start with original frame
        annotated_frame = frame.copy()
        
        # Check if we have any detections
        if results.boxes is None:
            print(f"Frame {self.frame_count}: No detections found")
            return annotated_frame
        
        # Get detection data
        boxes = results.boxes.xyxy.cpu().numpy()  # Use xyxy format for easier drawing
        confidences = results.boxes.conf.cpu().numpy()
        
        # Check if we have tracking IDs
        if results.boxes.id is not None:
            track_ids = results.boxes.id.cpu().numpy()
        else:
            # If no tracking IDs, create temporary ones
            track_ids = list(range(len(boxes)))
        
        print(f"Frame {self.frame_count}: Found {len(boxes)} detections")
        
        # Filter and select best detections
        valid_detections = []
        for i, (box, conf, track_id) in enumerate(zip(boxes, confidences, track_ids)):
            x1, y1, x2, y2 = box
            width = x2 - x1
            height = y2 - y1
            area = width * height
            
            # Filter by minimum size
            if area > 5000:  # Minimum area threshold
                valid_detections.append({
                    'box': box,
                    'confidence': conf,
                    'track_id': int(track_id),
                    'area': area
                })
        
        # Sort by area and take top 2
        valid_detections.sort(key=lambda x: x['area'], reverse=True)
        top_detections = valid_detections[:self.max_players]
        
        print(f"Frame {self.frame_count}: Drawing {len(top_detections)} bounding boxes")
        
        # Update active players
        self.active_players = {det['track_id'] for det in top_detections}
        
        # Colors for players
        colors = [(0, 255, 0), (0, 0, 255), (255, 0, 0), (255, 255, 0)]
        
        # Draw bounding boxes and labels
        for i, detection in enumerate(top_detections):
            x1, y1, x2, y2 = detection['box']
            confidence = detection['confidence']
            track_id = detection['track_id']
            
            # Convert coordinates to integers
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            
            # Choose color
            color = colors[i % len(colors)]
            
            # Draw thick bounding box
            cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 4)
            
            # Update position history
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2
            
            if track_id not in self.player_history:
                self.player_history[track_id] = []
            
            self.player_history[track_id].append((center_x, center_y))
            
            # Keep only recent history
            if len(self.player_history[track_id]) > 30:
                self.player_history[track_id] = self.player_history[track_id][-30:]
            
            # Draw center point
            cv2.circle(annotated_frame, (center_x, center_y), 8, color, -1)
            
            # Draw movement trail
            if len(self.player_history[track_id]) > 1:
                points = self.player_history[track_id][-15:]  # Last 15 points
                for j in range(1, len(points)):
                    cv2.line(annotated_frame, points[j-1], points[j], color, 3)
            
            # Create label
            label = f"Player {i+1} (ID:{track_id})"
            confidence_text = f"Conf: {confidence:.2f}"
            
            # Draw label background
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.8
            thickness = 2
            
            (label_w, label_h), _ = cv2.getTextSize(label, font, font_scale, thickness)
            (conf_w, conf_h), _ = cv2.getTextSize(confidence_text, font, font_scale-0.2, thickness-1)
            
            # Background rectangle for labels
            cv2.rectangle(annotated_frame, 
                         (x1, y1 - label_h - conf_h - 20), 
                         (x1 + max(label_w, conf_w) + 10, y1), 
                         color, -1)
            
            # Draw labels
            cv2.putText(annotated_frame, label, (x1 + 5, y1 - conf_h - 10), 
                       font, font_scale, (255, 255, 255), thickness)
            cv2.putText(annotated_frame, confidence_text, (x1 + 5, y1 - 5), 
                       font, font_scale-0.2, (255, 255, 255), thickness-1)
        
        # Add frame info
        info_text = f"Frame: {self.frame_count} | Players: {len(top_detections)}"
        cv2.putText(annotated_frame, info_text, (10, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 3)
        cv2.putText(annotated_frame, info_text, (10, 40), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 2)
        
        return annotated_frame