# Assignment: NumPy Speed Test
# Compare Python Lists vs NumPy Arrays using 1 million numbers

import time
import numpy as np

# -----------------------------
# Create 1 million numbers
# -----------------------------
size = 1000000

# Python list
python_list = list(range(size))

# NumPy array
numpy_array = np.arange(size)

# -----------------------------
# Python List Operation
# -----------------------------
start_time = time.time()

python_result = [x * 2 for x in python_list]

end_time = time.time()
python_time = end_time - start_time

# -----------------------------
# NumPy Array Operation
# -----------------------------
start_time = time.time()

numpy_result = numpy_array * 2

end_time = time.time()
numpy_time = end_time - start_time

# -----------------------------
# Display Results
# -----------------------------
print("Execution Time Comparison")
print("-------------------------")
print("Python List Time :", python_time, "seconds")
print("NumPy Array Time :", numpy_time, "seconds")

# -----------------------------
# Observations
# -----------------------------
print("\nObservations:")
print("1. NumPy array operations are faster than Python list operations.")
print("2. NumPy performs vectorized operations, which improves speed.")
print("3. Python lists process elements one by one, making them slower for large data.")