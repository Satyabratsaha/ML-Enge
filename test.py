# import matplotlib.pylab as plt
# plt.plot([1,2,3], [4,5,6])
# plt.show()

import matplotlib.pyplot as plt
import numpy as np

# Generate sample data
data = np.random.randn(1000)

# Create histogram
plt.hist(data, bins=30, color='skyblue', edgecolor='black')

# Add labels and title
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.title('Basic Histogram')

# Display the plot
plt.show()
