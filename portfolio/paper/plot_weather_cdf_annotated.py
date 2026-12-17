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

fig, ax = plt.subplots(figsize=(6, 4))
ax.ecdf(temps, linewidth=2)
ax.set_xlabel("Daily maximum temperature (°F)")
ax.set_ylabel("Fraction of days")
ax.set_yticks(np.arange(0, 1.1, 0.1))
ax.set_xlim(46, 77)
ax.set_ylim(0, 1.02)
ax.grid(alpha=0.3)

# Mark the 50th and 90th percentiles with dashed guide lines and a label.
for temp, frac, label in [(median, 0.5, f"50th percentile (median): {median:.0f}°F"),
                          (p90, 0.9, f"90th percentile: {p90:.0f}°F")]:
    ax.plot([46, temp], [frac, frac], "--", color="crimson", linewidth=1)
    ax.plot([temp, temp], [0, frac], "--", color="crimson", linewidth=1)
    ax.plot(temp, frac, "o", color="crimson", markersize=6, zorder=3)
    ax.annotate(label, (temp, frac), xytext=(-8, 6), textcoords="offset points",
                ha="right", color="crimson", fontsize=9, fontweight="bold")

fig.tight_layout()
fig.savefig("../assets/weather-cdf.png", dpi=200)
