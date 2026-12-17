import matplotlib.pyplot as plt
import numpy as np

# Daily maximum temperatures (F) at Philadelphia International Airport,
# November 1-30, 2026. Source: weather.gov > Past Weather (NOWData), station PHL.
temps = [60, 66, 71, 75, 74, 69, 59, 61, 62, 65,
         65, 65, 51, 48, 51, 56, 58, 66, 68, 70,
         66, 67, 69, 54, 48, 57, 59, 54, 58, 60]

# "inverted_cdf" gives the temperature where the CDF curve reaches each percentile.
median = np.percentile(temps, 50, method="inverted_cdf")
p90 = np.percentile(temps, 90, method="inverted_cdf")
print(f"50th percentile (median): {median:.0f} F")
print(f"90th percentile: {p90:.0f} F")

fig, ax = plt.subplots(figsize=(6, 4))
ax.ecdf(temps, linewidth=2)
ax.set_xlabel("Daily maximum temperature (°F)")
ax.set_ylabel("Fraction of days")
ax.set_yticks(np.arange(0, 1.1, 0.1))
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("figures/weather-cdf.png", dpi=200)
