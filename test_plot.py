import matplotlib
matplotlib.use('TkAgg')  # Try to force window to appear
import matplotlib.pyplot as plt

print("Creating simple plot...")
plt.figure()
plt.plot([1, 2, 3], [1, 2, 3], 'ro-')
plt.title("Test Plot")
print("Attempting to show plot...")
plt.show(block=True)
print("Plot window closed")