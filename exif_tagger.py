"""
EXIF Tagger Tool
Handles adding names and metadata to photo EXIF data
"""

import piexif
from PIL import Image
import shutil
from config import Config

class ExifTagger:
    def __init__(self):
        pass
    
    def tag_photo_with_names(self, input_path, output_path, names):
        """
        Tag a photo with people's names in EXIF metadata
        
        Args:
            input_path: Path to the original photo
            output_path: Path where tagged photo will be saved
            names: List of names to add to the photo
        """
        try:
            # Make a copy first (never modify originals directly)
            shutil.copy2(input_path, output_path)
            
            # Open the image
            img = Image.open(output_path)
            
            # Try to load existing EXIF data
            try:
                exif_dict = piexif.load(img.info.get('exif', b''))
            except:
                # Create new EXIF dict if none exists
                exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}}
            
            # Create a names string
            names_str = ", ".join(names)
            
            # Add names to UserComment (EXIF field)
            if Config.TAG_USERCOMMENT:
                # UserComment needs to be encoded with a specific prefix
                user_comment = b'ASCII\x00\x00\x00' + names_str.encode('ascii', errors='ignore')
                exif_dict["Exif"][piexif.ExifIFD.UserComment] = user_comment
            
            # Add to ImageDescription (visible in many photo viewers)
            if Config.TAG_DESCRIPTION:
                description = f"People: {names_str}"
                exif_dict["0th"][piexif.ImageIFD.ImageDescription] = description.encode('utf-8')
            
            # Dump EXIF back to bytes
            exif_bytes = piexif.dump(exif_dict)
            
            # Save with new EXIF data
            img.save(output_path, exif=exif_bytes, quality=95)
            
            return True
            
        except Exception as e:
            print(f"  Error tagging {input_path}: {e}")
            return False
    
    def read_names_from_photo(self, image_path):
        """
        Read names from a photo's EXIF data
        
        Args:
            image_path: Path to the photo
            
        Returns:
            List of names found in the photo metadata
        """
        try:
            img = Image.open(image_path)
            exif_dict = piexif.load(img.info.get('exif', b''))
            
            names = []
            
            # Try to read from UserComment
            if piexif.ExifIFD.UserComment in exif_dict.get("Exif", {}):
                user_comment = exif_dict["Exif"][piexif.ExifIFD.UserComment]
                # Remove the ASCII prefix
                if user_comment.startswith(b'ASCII\x00\x00\x00'):
                    comment_text = user_comment[8:].decode('ascii', errors='ignore')
                    names = [name.strip() for name in comment_text.split(',')]
            
            # Try to read from ImageDescription
            if not names and piexif.ImageIFD.ImageDescription in exif_dict.get("0th", {}):
                description = exif_dict["0th"][piexif.ImageIFD.ImageDescription].decode('utf-8')
                if description.startswith("People: "):
                    names_str = description.replace("People: ", "")
                    names = [name.strip() for name in names_str.split(',')]
            
            return names
            
        except Exception as e:
            print(f"Error reading metadata from {image_path}: {e}")
            return []
