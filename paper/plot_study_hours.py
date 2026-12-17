import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = [3, 3, 3, 3, 3, 1, 1]
colors = ["#378ADD"] * 5 + ["#EF9F27"] * 2

fig, ax = plt.subplots(figsize=(3.3, 2.2))
bars = ax.bar(days, hours, color=colors, width=0.65)
ax.bar_label(bars, fmt="%g", fontsize=8, padding=2)

ax.set_xlabel("Day of the week", fontsize=9)
ax.set_ylabel("Hours studied", fontsize=9)
ax.set_ylim(0, 3.6)
ax.set_yticks(range(0, 4))
ax.tick_params(labelsize=8)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("figures/study-hours.pdf")
fig.savefig("figures/study-hours.png", dpi=300)
