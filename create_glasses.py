import cv2
import numpy as np
import os

# Use absolute path for resources directory
script_dir = os.path.dirname(os.path.abspath(__file__))
resources_dir = os.path.join(script_dir, 'resources')
if not os.path.exists(resources_dir):
    os.makedirs(resources_dir)

# Create a simple transparent glasses image
glasses_width = 300
glasses_height = 100
glasses_img = np.zeros((glasses_height, glasses_width, 4), dtype=np.uint8)

# Draw the frame
frame_color = (0, 0, 0, 255)  # Black with full opacity
lens_color = (0, 0, 0, 80)    # Black with some transparency

# Draw the left lens (circle)
cv2.circle(glasses_img, (int(glasses_width * 0.25), int(glasses_height * 0.5)), 
           int(glasses_height * 0.4), lens_color, -1)
cv2.circle(glasses_img, (int(glasses_width * 0.25), int(glasses_height * 0.5)), 
           int(glasses_height * 0.4), frame_color, 2)

# Draw the right lens (circle)
cv2.circle(glasses_img, (int(glasses_width * 0.75), int(glasses_height * 0.5)), 
           int(glasses_height * 0.4), lens_color, -1)
cv2.circle(glasses_img, (int(glasses_width * 0.75), int(glasses_height * 0.5)), 
           int(glasses_height * 0.4), frame_color, 2)

# Draw the bridge
cv2.line(glasses_img, 
         (int(glasses_width * 0.25) + int(glasses_height * 0.4), int(glasses_height * 0.5)),
         (int(glasses_width * 0.75) - int(glasses_height * 0.4), int(glasses_height * 0.5)),
         frame_color, 2)

# Save the image
cv2.imwrite(os.path.join(resources_dir, 'glasses.png'), glasses_img)
print(f"Created glasses image at {os.path.join(resources_dir, 'glasses.png')}")
