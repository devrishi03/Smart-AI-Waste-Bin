# Smart AI Waste Bin
# Sensor Data Collection

import random
import time

print("Smart AI Waste Bin Started...")

while True:
    waste_level = random.randint(0, 100)
    print(f"Waste Level: {waste_level}%")
    time.sleep(2)
