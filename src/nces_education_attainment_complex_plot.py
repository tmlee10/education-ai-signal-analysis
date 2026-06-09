import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

data = [
    {"Category": "Total", "High school completion or higher": 91.4, "Bachelor's or higher": 38.3},
    {"Category": "American Indian/\nAlaska Native", "High school completion or higher": 90.5, "Bachelor's or higher": 19.8},
    {"Category": "Asian/Pacific Islander", "High school completion or higher": 92.4, "Bachelor's or higher": 61.0},
    {"Category": "Asian", "High school completion or higher": 92.4, "Bachelor's or higher": 62.9},
    {"Category": "Pacific Islander", "High school completion or higher": 92.9, "Bachelor's or higher": 27.1},
    {"Category": "Black", "High school completion or higher": 91.3, "Bachelor's or higher": 29.0},
    {"Category": "Hispanic", "High school completion or higher": 75.5, "Bachelor's or higher": 21.5},
    {"Category": "White", "High school completion or higher": 95.5, "Bachelor's or higher": 42.3},
    {"Category": "Two or more races", "High school completion or higher": 94.4, "Bachelor's or higher": 37.5},
]

df = pd.DataFrame(data)
df["Attainment gap"] = df["High school completion or higher"] - df["Bachelor's or higher"]
df = df.sort_values("Attainment gap", ascending=True).reset_index(drop=True)

y = range(len(df))

fig, ax = plt.subplots(figsize=(13, 8))
ax.hlines(
    y=y,
    xmin=df["Bachelor's or higher"],
    xmax=df["High school completion or higher"],
    linewidth=3,
    alpha=0.55,
)
ax.scatter(df["Bachelor's or higher"], y, s=90, marker="o", label="Bachelor's or higher")
ax.scatter(df["High school completion or higher"], y, s=90, marker="s", label="High school completion or higher")

for i, row in df.iterrows():
    bachelor = row["Bachelor's or higher"]
    high_school = row["High school completion or higher"]
    gap = row["Attainment gap"]
    midpoint = (bachelor + high_school) / 2

    ax.text(midpoint, i + 0.12, f"gap {gap:.1f} pts", ha="center", va="bottom", fontsize=8)
    ax.text(bachelor - 1.2, i, f"{bachelor:.1f}", ha="right", va="center", fontsize=8)
    ax.text(high_school + 1.2, i, f"{high_school:.1f}", ha="left", va="center", fontsize=8)

ax.set_yticks(list(y))
ax.set_yticklabels(df["Category"])
ax.set_xlim(0, 105)
ax.set_xlabel("Percent of persons age 25 and over")
ax.set_title("U.S. Educational Attainment by Race/Ethnicity, 2023\nNCES Digest Table 104.10")
ax.grid(axis="x", alpha=0.35)
ax.legend(loc="lower right")
fig.tight_layout()

Path("output").mkdir(exist_ok=True)
fig.savefig("output/nces_education_attainment_complex_plot.png", dpi=200, bbox_inches="tight")
plt.show()
