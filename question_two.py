import numpy as np
import matplotlib.pyplot as plt
# # Matplotlib is a python library for creating visualizations.
# # It lets you plot graphs, charts, and histograms to better understand data.
print("Libraries imported successfully")

# Question Two:         
# a) generating random samples
# It structures daily arrivals for 1,000 days, showing the variation around the average of 5 customers
r = np.random.poisson(lam=5, size=1000)
print(r)


#b)
# Mean finds the average number of arrivals across all samples.
# Variance measures how spread out the arrivals are around that average
# For a Poisson distribution, the mean and variance should be close to the same value
mean = np.mean(r)
variance = np.var(r)
print("Mean:", mean)
print("Variance:", variance)


# C) plotting the histogram
# # Histogram gives a clear picture of the distribution of daily arrivals around 5.
# # Here, it generates 1,000 samples of arrivals (average 5/day).
# # Builds bins to align bars neatly with integer counts.
# # Plots a histogram showing how often each arrival number occurs.
# # Saves the plot as poisson_histogram.png and displays it.
r = np.random.poisson(lam=5, size=1000)
bins = np. arange(r.min(), r.max() + 2) - 0.5
plt.hist(r, bins=15, color="skyblue", edgecolor="black")
plt.title("Poisson Distribution")
plt.xlabel("Number of customer arrivals")
plt.ylabel("Frequency")
plt.grid(True)
plt.xticks(np.arange(r.min(), r.max() +1))
plt.savefig("poisson_histogram.png")
plt.show()


