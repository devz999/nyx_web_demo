from PIL import Image
import numpy as np

# Load images
pack1 = Image.open("C:\\Users\\dev99kf\\Downloads\\pack1.png").convert("RGBA")
pack2 = Image.open("C:\\Users\\dev99kf\\Downloads\\pack2.png").convert("RGBA")

# Convert to numpy arrays
p1 = np.array(pack1)
p2 = np.array(pack2)

# Define black mask (strict black)
black1 = (p1[:, :, 0] == 0) & (p1[:, :, 1] == 0) & (p1[:, :, 2] == 0)
black2 = (p2[:, :, 0] == 0) & (p2[:, :, 1] == 0) & (p2[:, :, 2] == 0)

# Pixels that are black in BOTH images
common_black = black1 & black2

# Make those pixels transparent in pack1
p1[common_black, 3] = 0  # alpha channel -> 0 (transparent)

# Save result
result = Image.fromarray(p1)
result.save("C:\\Users\\dev99kf\\Downloads\\pack1_modified.png")

print("Done. Saved as pack1_modified.png")