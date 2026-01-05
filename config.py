"""
Configuration settings for the Family Photo Tagger
Modify these settings to customize the behavior
"""

class Config:
    # Directory paths
    ENCODINGS_DIR = "encodings"
    TRAINING_PHOTOS_DIR = "training_photos"
    OUTPUT_DIR = "output"
    
    # Face recognition settings
    ENCODINGS_FILE = "encodings/family_encodings.pkl"
    FACE_MATCH_TOLERANCE = 0.6  # Lower = more strict (0.0 to 1.0)
    
    # EXIF tagging settings
    TAG_KEYWORDS = True  # Add names as IPTC keywords
    TAG_USERCOMMENT = True  # Add names to EXIF UserComment
    TAG_DESCRIPTION = True  # Add names to image description
    
    # Processing settings
    MAX_FACE_DISTANCE = 0.6  # Maximum distance for face matching
    DETECT_FACES_MODEL = "hog"  # "hog" (faster) or "cnn" (more accurate, needs GPU)
    
    # Age-based encoding (optional feature for future)
    USE_AGE_RANGES = False
    AGE_RANGES = {
        "baby": (0, 4),
        "child": (5, 12),
        "teen": (13, 17),
        "adult": (18, 100)
    }
