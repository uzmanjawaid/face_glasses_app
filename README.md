# Face Glasses App

A Python AI application with a graphical user interface (GUI) that lets you upload a photo and automatically adds glasses to the faces of people present in the image.

## Features
- Upload any image containing faces
- Automatic face detection using OpenCV
- Adds glasses to each detected face
- Save the processed image
- Simple and intuitive Tkinter GUI

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/face_glasses_app.git
   cd face_glasses_app
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add a glasses image:**
   - Place a transparent PNG image named `glasses.png` in the `resources` folder.
   - You can use the provided `create_glasses.py` script to generate a simple sample glasses image.

## Usage

1. **Run the application:**
   ```bash
   python app.py
   ```

2. **Steps:**
   - Click "Upload Image" to select a photo
   - Click "Add Glasses" to detect faces and add glasses
   - Click "Save Image" to save the result

## How it Works
- Uses OpenCV's Haar Cascade classifier for face detection
- Overlays a transparent glasses image on each detected face
- GUI built with Tkinter and image display handled by Pillow

## Troubleshooting
- If no faces are detected, try a clearer, front-facing photo
- If glasses do not appear, ensure your `glasses.png` has an alpha channel (transparency)
- For any issues, check the terminal for error messages

## License
MIT License

## Credits
- [OpenCV](https://opencv.org/)
- [Pillow](https://python-pillow.org/)
- [NumPy](https://numpy.org/)

---
Feel free to fork, contribute, or open issues!
