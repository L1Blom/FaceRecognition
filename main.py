"""
Family Photo Recognition and Tagging System
Main entry point for the application
"""

import os
import sys
from pathlib import Path
from face_recognition_tool import FaceRecognitionTool
from exif_tagger import ExifTagger
from config import Config

def setup_directories():
    """Create necessary directories if they don't exist"""
    directories = [
        Config.ENCODINGS_DIR,
        Config.TRAINING_PHOTOS_DIR,
        Config.OUTPUT_DIR
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Directory ready: {directory}")

def train_faces(face_tool):
    """Train the face recognition system with family photos"""
    print("\n=== Training Face Recognition ===")
    
    if not os.path.exists(Config.TRAINING_PHOTOS_DIR):
        print(f"Please create '{Config.TRAINING_PHOTOS_DIR}' directory and add training photos")
        print("Organize as: training_photos/person_name/photo1.jpg")
        return False
    
    # Load training photos organized by person name
    for person_dir in Path(Config.TRAINING_PHOTOS_DIR).iterdir():
        if person_dir.is_dir():
            person_name = person_dir.name
            photos = list(person_dir.glob("*.jpg")) + list(person_dir.glob("*.jpeg")) + list(person_dir.glob("*.png"))
            
            if photos:
                print(f"\nTraining on {len(photos)} photos of {person_name}...")
                for photo in photos:
                    face_tool.add_known_face(str(photo), person_name)
    
    # Save encodings
    face_tool.save_encodings()
    print("\n✓ Training complete!")
    return True

def process_photos(face_tool, exif_tool, photo_dir):
    """Process photos in a directory: recognize faces and tag with names"""
    print(f"\n=== Processing Photos in {photo_dir} ===")
    
    photo_dir = Path(photo_dir)
    if not photo_dir.exists():
        print(f"Error: Directory '{photo_dir}' not found")
        return
    
    photo_files = list(photo_dir.glob("*.jpg")) + list(photo_dir.glob("*.jpeg")) + list(photo_dir.glob("*.JPG"))
    
    if not photo_files:
        print("No photos found in directory")
        return
    
    print(f"Found {len(photo_files)} photos to process\n")
    
    for photo_path in photo_files:
        print(f"Processing: {photo_path.name}")
        
        # Recognize faces
        recognized_names = face_tool.recognize_faces(str(photo_path))
        
        if recognized_names:
            print(f"  Found: {', '.join(recognized_names)}")
            
            # Tag the photo with EXIF data
            output_path = Path(Config.OUTPUT_DIR) / photo_path.name
            exif_tool.tag_photo_with_names(str(photo_path), str(output_path), recognized_names)
            print(f"  ✓ Tagged and saved to: {output_path}")
        else:
            print(f"  No recognized faces")
        print()

def main():
    """Main application workflow"""
    print("=" * 50)
    print("Family Photo Recognition & Tagging System")
    print("=" * 50)
    
    # Setup
    setup_directories()
    
    # Initialize tools
    face_tool = FaceRecognitionTool()
    exif_tool = ExifTagger()
    
    # Menu
    while True:
        print("\n" + "=" * 50)
        print("What would you like to do?")
        print("1. Train face recognition (add/update family members)")
        print("2. Process photos (recognize and tag)")
        print("3. View known faces")
        print("4. Exit")
        print("=" * 50)
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            train_faces(face_tool)
        
        elif choice == "2":
            # Load existing encodings if available
            if face_tool.load_encodings():
                photo_dir = input("\nEnter path to photos directory: ").strip()
                if photo_dir:
                    process_photos(face_tool, exif_tool, photo_dir)
            else:
                print("\nNo trained faces found. Please train first (option 1)")
        
        elif choice == "3":
            known = face_tool.get_known_names()
            if known:
                print(f"\nKnown faces ({len(known)}): {', '.join(known)}")
            else:
                print("\nNo trained faces yet")
        
        elif choice == "4":
            print("\nGoodbye!")
            break
        
        else:
            print("\nInvalid choice, please try again")

if __name__ == "__main__":
    main()
