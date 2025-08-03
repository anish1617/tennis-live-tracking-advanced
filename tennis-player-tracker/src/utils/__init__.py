"""
Utils module for video processing and other utilities
"""

from .video_processor import VideoProcessor

# Make VideoProcessor available when importing the utils package
__all__ = ["VideoProcessor"]