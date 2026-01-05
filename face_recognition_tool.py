"""
Face Recognition Tool
Handles face detection, encoding, and recognition
"""

import face_recognition
import pickle
import os
from pathlib import Path
from config import Config

class FaceRecognitionTool:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        self.encodings_file = Config.ENCODINGS_FILE
    
    def add_known_face(self, image_path, person_name):
        """
        Add a person's face to the known faces database
        
        Args:
            image_path: Path to the image file
            person_name: Name of the person in the image
        """
        try:
            # Load image
            image = face_recognition.load_image_file(image_path)
            
            # Get face encodings
            face_encodings = face_recognition.face_encodings(image)
            
            if len(face_encodings) == 0:
                print(f"  ⚠ No face found in {os.path.basename(image_path)}")
                return False
            
            if len(face_encodings) > 1:
                print(f"  ⚠ Multiple faces in {os.path.basename(image_path)}, using first face")
            
            # Add the first face encoding
            self.known_face_encodings.append(face_encodings[0])
            self.known_face_names.append(person_name)
            print(f"  ✓ Added face from {os.path.basename(image_path)}")
            return True
            
        except Exception as e:
            print(f"  ✗ Error processing {image_path}: {e}")
            return False
    
    def save_encodings(self):
        """Save face encodings to file"""
        Path(Config.ENCODINGS_DIR).mkdir(parents=True, exist_ok=True)
        
        data = {
            "encodings": self.known_face_encodings,
            "names": self.known_face_names
        }
        
        with open(self.encodings_file, "wb") as f:
            pickle.dump(data, f)
        
        print(f"\n✓ Saved {len(self.known_face_names)} face encodings to {self.encodings_file}")
    
    def load_encodings(self):
        """Load face encodings from file"""
        if not os.path.exists(self.encodings_file):
            print(f"No encodings file found at {self.encodings_file}")
            return False
        
        try:
            with open(self.encodings_file, "rb") as f:
                data = pickle.load(f)
            
            self.known_face_encodings = data["encodings"]
            self.known_face_names = data["names"]
            
            print(f"✓ Loaded {len(self.known_face_names)} face encodings")
            return True
            
        except Exception as e:
            print(f"Error loading encodings: {e}")
            return False
    
    def recognize_faces(self, image_path):
        """
        Recognize faces in an image
        
        Args:
            image_path: Path to the image to analyze
            
        Returns:
            List of recognized names (may include duplicates if same person appears multiple times)
        """
        try:
            # Load the image
            image = face_recognition.load_image_file(image_path)
            
            # Find faces
            face_locations = face_recognition.face_locations(
                image, 
                model=Config.DETECT_FACES_MODEL
            )
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            recognized_names = []
            
            for face_encoding in face_encodings:
                # Compare with known faces
                matches = face_recognition.compare_faces(
                    self.known_face_encodings,
                    face_encoding,
                    tolerance=Config.FACE_MATCH_TOLERANCE
                )
                
                name = "Unknown"
                
                # Find the best match
                if True in matches:
                    # Get face distances
                    face_distances = face_recognition.face_distance(
                        self.known_face_encodings,
                        face_encoding
                    )
                    
                    best_match_index = face_distances.argmin()
                    
                    if matches[best_match_index]:
                        name = self.known_face_names[best_match_index]
                
                if name != "Unknown":
                    recognized_names.append(name)
            
            # Remove duplicates while preserving order
            return list(dict.fromkeys(recognized_names))
            
        except Exception as e:
            print(f"  Error recognizing faces in {image_path}: {e}")
            return []
    
    def get_known_names(self):
        """Get list of unique known person names"""
        return list(set(self.known_face_names))
