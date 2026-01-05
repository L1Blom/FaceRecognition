# Family Photo Recognition & Tagging System

A Python tool to automatically recognize family members in your photos and tag them with EXIF metadata.

## Features

- 🔍 Face recognition using machine learning
- 🏷️ Automatic EXIF metadata tagging
- 👨‍👩‍👧‍👦 Support for multiple family members
- 📁 Batch processing of photo directories
- 💾 Persistent face encodings (no need to retrain every time)

## Installation

### Prerequisites

- Python 3.7 or higher
- cmake (required for dlib)

### Setup

1. Clone this repository:
```bash
git clone <your-repo-url>
cd family-photo-tagger
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note:** Installing `dlib` can take some time. On some systems, you may need to install cmake first:
- **macOS**: `brew install cmake`
- **Ubuntu/Debian**: `sudo apt-get install cmake`
- **Windows**: Download from https://cmake.org/download/

## Quick Start

### 1. Prepare Training Photos

Create a directory structure like this:

```
training_photos/
├── Mom/
│   ├── photo1.jpg
│   ├── photo2.jpg
│   └── photo3.jpg
├── Dad/
│   ├── photo1.jpg
│   └── photo2.jpg
└── Sarah/
    ├── photo1.jpg
    ├── photo2.jpg
    └── photo3.jpg
```

**Tips for training photos:**
- Use 5-10 clear photos per person
- Include different angles and expressions
- Ensure good lighting
- One face per photo works best

### 2. Run the Application

```bash
python main.py
```

### 3. Train Face Recognition

- Select option 1 to train
- The system will process all photos in `training_photos/`
- Face encodings are saved to `encodings/family_encodings.pkl`

### 4. Process Your Photos

- Select option 2 to process photos
- Enter the path to your photo directory
- Tagged photos are saved to the `output/` directory

## Project Structure

```
family-photo-tagger/
├── main.py                    # Main application
├── config.py                  # Configuration settings
├── face_recognition_tool.py   # Face recognition logic
├── exif_tagger.py            # EXIF metadata handling
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── .gitignore               # Git ignore rules
├── encodings/               # Stored face encodings (created automatically)
├── training_photos/         # Your training photos (you create this)
├── output/                  # Tagged photos (created automatically)
└── venv/                    # Virtual environment (gitignored)
```

## Configuration

Edit `config.py` to customize:

- **FACE_MATCH_TOLERANCE**: Lower = more strict matching (default: 0.6)
- **DETECT_FACES_MODEL**: "hog" (faster) or "cnn" (more accurate, needs GPU)
- **TAG_KEYWORDS**: Enable/disable IPTC keyword tagging
- Directory paths and more

## Important Notes

### Children's Photos

Face recognition accuracy decreases with age differences. For best results:
- Create separate training sets for different age ranges
- Update encodings every few years
- Babies/toddlers (0-4 years) have the most difficulty

### Privacy & Security

- Keep your `encodings/` directory secure (contains biometric data)
- Never commit actual photos to git
- Consider encrypting the encodings file for sensitive data

### Photo Safety

- **Always work on copies** of your photos
- Original photos in `training_photos/` are never modified
- Tagged photos are saved to `output/` directory
- Test on a few photos first before batch processing

## Troubleshooting

**"No face found in image"**
- Ensure faces are clearly visible and well-lit
- Try photos with frontal or near-frontal faces
- Check image isn't corrupted

**"dlib installation failed"**
- Install cmake first (see Installation section)
- On Windows, you may need Visual Studio Build Tools

**Low recognition accuracy**
- Add more training photos per person
- Use photos from different angles
- Adjust FACE_MATCH_TOLERANCE in config.py

## Future Enhancements

- [ ] Age-range based encodings
- [ ] GUI interface
- [ ] Cloud storage integration
- [ ] Video processing support
- [ ] Facial landmark detection

## License

This project is for personal use. Respect privacy when using face recognition technology.

## Contributing

Feel free to submit issues and enhancement requests!
