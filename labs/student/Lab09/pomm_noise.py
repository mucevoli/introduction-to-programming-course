# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

POMMdata = np.loadtxt("data/POMM.NA.tenv3",skiprows=1, usecols=(2,8,10))
#print(POMMdata.shape)
#print(POMMdata[:3])


# Step 2. Make year, east_mm and north_mm from the three columns.
year = POMMdata[:,0]
east_mm = POMMdata[:,1] * 1000
north_mm = POMMdata[:,2] * 1000

#print(east_mm[:5])

# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
mask_time = year < 2004.742
t = year[mask_time]
east = east_mm[mask_time]
print(t[0],t[-1])

#print(len(east))
#print("Number of days recorded before the earthquake: " + str(len(t)))

# Step 4. Plot east against t. Save results/east_raw.png.

plt.plot(t, east,".", markersize=2,)
plt.xlabel("year")
plt.ylabel("east_mm displacement")
plt.title("This is a big beautifuol plot")
plt.savefig("results/POMM_east_plot.png")
plt.close()

# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.
slope, intercept = np.polyfit(t,east,1)
print(slope)
print(intercept)
trend = t * slope + intercept
residual = east - trend


# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
plt.plot(t, residual, ".", markersize=2)
plt.title("residual plot")
plt.savefig("results/POMM_residual_plot.png")
plt.close()

plt.plot(t, trend)
plt.title("trend plot")
plt.savefig("results/POMM_trend_plot.png")
plt.close()

# Step 7. Print the standard deviation of east and of residual.

# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
