from PIL import Image
import numpy as np

# Create a simple test image
img = Image.new('RGB', (400, 300), color='blue')
img.save('uploads/test_image.png')
print("Test image created: uploads/test_image.png")
