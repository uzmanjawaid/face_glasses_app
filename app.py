import os
import sys
import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, Button, Label, Frame
from PIL import Image, ImageTk

class FaceGlassesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Glasses App")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Initialize variables
        self.image_path = None
        self.original_image = None
        self.processed_image = None
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.glasses_img = None
        
        # Try to load glasses image
        glasses_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resources", "glasses.png")
        print(f"Looking for glasses at: {glasses_path}")
        if os.path.exists(glasses_path):
            self.glasses_img = cv2.imread(glasses_path, cv2.IMREAD_UNCHANGED)
            print("Glasses image loaded successfully")
        else:
            print(f"WARNING: Glasses image not found at {glasses_path}")
        
        # Create UI
        self.create_widgets()
    
    def create_widgets(self):
        # Main frame
        main_frame = Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Buttons frame
        btn_frame = Frame(main_frame)
        btn_frame.pack(side=tk.TOP, fill=tk.X)
        
        # Upload button
        upload_btn = Button(btn_frame, text="Upload Image", command=self.upload_image, width=15)
        upload_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Process button
        process_btn = Button(btn_frame, text="Add Glasses", command=self.process_image, width=15)
        process_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Save button
        save_btn = Button(btn_frame, text="Save Image", command=self.save_image, width=15)
        save_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Image display label
        self.image_label = Label(main_frame, text="Upload an image to begin", bg="#f0f0f0")
        self.image_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Status label
        self.status_label = Label(main_frame, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
        )
        
        if file_path:
            self.image_path = file_path
            self.original_image = cv2.imread(file_path)
            self.processed_image = self.original_image.copy()
            self.display_image(self.original_image)
            self.status_label.config(text=f"Loaded image: {os.path.basename(file_path)}")
    
    def process_image(self):
        if self.original_image is None:
            self.status_label.config(text="Please upload an image first")
            return
        
        if self.glasses_img is None:
            glasses_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resources", "glasses.png")
            print(f"Trying to load glasses from: {glasses_path}")
            if os.path.exists(glasses_path):
                self.glasses_img = cv2.imread(glasses_path, cv2.IMREAD_UNCHANGED)
                print("Glasses loaded successfully")
            else:
                self.status_label.config(text=f"Glasses image not found at {glasses_path}")
                print(f"ERROR: Glasses image not found at {glasses_path}")
                return
        
        # Convert image to grayscale for face detection
        gray = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        # Create a copy of the original image
        result_image = self.original_image.copy()
        
        face_count = 0
        # Add glasses to each detected face
        for (x, y, w, h) in faces:
            face_count += 1
            
            # Calculate glasses position and size
            glasses_width = w
            glasses_height = int(glasses_width * self.glasses_img.shape[0] / self.glasses_img.shape[1])
            
            # Position glasses at about eye level (about 25% down from top of face)
            glasses_y = y + int(h * 0.25)
            
            # Resize glasses to fit the face
            glasses_resized = cv2.resize(self.glasses_img, (glasses_width, glasses_height))
            
            # Add glasses to the image
            self.overlay_transparent(result_image, glasses_resized, x, glasses_y)
        
        self.processed_image = result_image
        self.display_image(result_image)
        
        if face_count > 0:
            self.status_label.config(text=f"Added glasses to {face_count} face(s)")
        else:
            self.status_label.config(text="No faces detected in the image")
    
    def overlay_transparent(self, background, overlay, x, y):
        # Check if overlay has alpha channel
        if overlay.shape[2] < 4:
            self.status_label.config(text="Glasses image needs transparency (PNG with alpha channel)")
            return
        
        # Extract alpha channel
        alpha = overlay[:, :, 3] / 255.0
        
        # Get image dimensions
        h, w = overlay.shape[:2]
        
        # Ensure overlay is within background bounds
        if y + h > background.shape[0] or x + w > background.shape[1]:
            h = min(h, background.shape[0] - y)
            w = min(w, background.shape[1] - x)
            overlay = overlay[:h, :w]
            alpha = alpha[:h, :w]
        
        # Apply overlay with alpha blending
        for c in range(3):
            background[y:y+h, x:x+w, c] = (1 - alpha) * background[y:y+h, x:x+w, c] + alpha * overlay[:h, :w, c]
    
    def display_image(self, cv_image):
        # Convert from BGR (OpenCV format) to RGB (PIL format)
        image_rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_image = Image.fromarray(image_rgb)
        
        # Resize image to fit the display area while maintaining aspect ratio
        display_width = 780
        display_height = 500
        
        img_width, img_height = pil_image.size
        ratio = min(display_width/img_width, display_height/img_height)
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)
        
        pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)
        
        # Convert to PhotoImage for Tkinter
        tk_image = ImageTk.PhotoImage(pil_image)
        
        # Update the image label
        self.image_label.config(image=tk_image, text="")
        self.image_label.image = tk_image  # Keep a reference to prevent garbage collection
    
    def save_image(self):
        if self.processed_image is None:
            self.status_label.config(text="No processed image to save")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png"), ("All files", "*.*")]
        )
        
        if file_path:
            cv2.imwrite(file_path, self.processed_image)
            self.status_label.config(text=f"Image saved as {os.path.basename(file_path)}")

if __name__ == "__main__":
    # Create root window
    root = tk.Tk()
    
    # Create app instance
    app = FaceGlassesApp(root)
    
    # Start the main loop
    root.mainloop()
