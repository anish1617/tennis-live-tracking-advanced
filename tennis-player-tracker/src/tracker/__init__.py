"""
Tracker module for tennis player detection and tracking
"""

from .player_detector import PlayerDetector

# Make PlayerDetector available when importing the tracker package
__all__ = ["PlayerDetector"]