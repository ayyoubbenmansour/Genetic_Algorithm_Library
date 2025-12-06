import sys
import cv2
from pprint import pprint
import numpy as np
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selection_algorithms.genetic_algorithm import GeneticAlgorithm
from selection_algorithms.config import Config

# Define fitness function
def fitness_func(chromosome):
    fitness = 0
    for i in range(0, len(target_pixels)):
        fitness += pow((target_pixels[i] - chromosome.genes[i]), 2)

    return fitness    

# Read example image (from parent images directory)
image = cv2.imread('../images/s.jpg', 0)

# Convert Image to List
target_pixels = image.flatten().tolist()

# Convert 255's to 1 and rest to 0
# This is done in order to create binary image
for i in range(0, len(target_pixels)):
    if target_pixels[i] == 255:
        target_pixels[i] = 1
    else:
        target_pixels[i] = 0

image = np.reshape(target_pixels, (20, 20)) * 255.0

# Callback function executed after each generation
def on_generation(generation, best):
    individual = np.array(best.genes)
    individual = individual * 255.0
    individual = np.reshape(individual, (20, 20))
    individual = cv2.resize(individual, (200, 200))

    # Show original Image and Formed Image at each step
    cv2.imshow("original Image", cv2.resize(image, (200, 200)))
    cv2.imshow("formed image", individual)
    key = cv2.waitKey(1)

# Run evolution
util = GeneticAlgorithm()
result = util.evolve(300, fitness_func, callback=on_generation)

# Show final result
final = np.array(result.genes)
final = final * 255.0
final = np.reshape(final, (20, 20))
cv2.imshow("formed image", final)
cv2.waitKey(0)
