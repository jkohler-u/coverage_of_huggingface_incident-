import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("frame_scores/ai_discourse_frame_scores.csv")

frames = ["attribution", "human_interest", "conflict", "morality", "economic"]
frame_labels = ["Attribution", "Human interest", "Conflict", "Morality", "Economic"]

# ---- Plot 1: average score by frame, by newspaper (grouped bars) ----
means = df.groupby("newspaper")[frames].mean()   # rows = newspapers, cols = frames

newspaper_colors = {
    "Bild": "lightblue",
    "SZ": "darkblue",
    "NYP": "orange",
    "NYT": "darkred",
}

x = np.arange(len(frames))
n_papers = len(means)
width = 0.8 / n_papers

fig, ax = plt.subplots(figsize=(9, 5))
for i, (paper, row) in enumerate(means.iterrows()):
    offset = (i - (n_papers - 1) / 2) * width
    ax.bar(x + offset, row.values, width, label=paper,
           color=newspaper_colors.get(paper))

ax.set_xticks(x)
ax.set_xticklabels(frame_labels)
ax.set_ylabel("Mean frame score")
ax.set_title("Average frame score by newspaper")
ax.legend(title="Newspaper")
ax.axhline(0, color="grey", linewidth=0.8)
plt.tight_layout()
plt.savefig("avg_frame_by_newspaper.png", dpi=300)
plt.show()

# ---- Plot 2: all articles by frame, one distinct color per newspaper ----
fig, ax = plt.subplots(figsize=(9, 5))
rng = np.random.default_rng(0)

papers = sorted(df["newspaper"].dropna().unique())

# Reuse the newspaper colors defined for Plot 1
color_map = {paper: newspaper_colors.get(paper) for paper in papers}

for j, frame in enumerate(frames):
    for paper in papers:
        sub = df[df["newspaper"] == paper]
        jitter = rng.uniform(-0.15, 0.15, len(sub))
        ax.scatter(np.full(len(sub), j) + jitter, sub[frame],
                   color=color_map[paper], alpha=0.8, s=40,
                   edgecolor="white", linewidth=0.5,
                   label=paper if j == 0 else None)

ax.set_xticks(range(len(frames)))
ax.set_xticklabels(frame_labels)
ax.axhline(0, color="grey", linewidth=0.8)
ax.set_ylabel("Frame score")
ax.set_title("Article-level frame scores by newspaper")
ax.legend(title="Newspaper")
plt.tight_layout()
plt.savefig("article_frame_scatter.png", dpi=300)
plt.show()