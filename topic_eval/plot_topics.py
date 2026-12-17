import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("mapped_stage2.csv")

## ---- Plot 3: final mapped topics counts, one subplot per newspaper ----
df = df.dropna(subset=["newspaper", "final_mapped_topics"])
df["final_mapped_topics"] = df["final_mapped_topics"].str.strip()

# Relative counts: for each newspaper, the share (%) of its articles per topic.
# normalize="columns" makes each newspaper's column sum to 100.
rel = pd.crosstab(
    df["final_mapped_topics"],
    df["newspaper"],
    normalize="columns"
) * 100

# Keep "Other" at the bottom of the stack and give it a neutral grey.
topic_names = rel.index.tolist()
other_topics = [topic for topic in topic_names if str(topic).strip().lower() == "other"]
regular_topics = [topic for topic in topic_names if str(topic).strip().lower() != "other"]
rel = rel.reindex(regular_topics + other_topics)

rainbow_colors = plt.cm.rainbow(np.linspace(0, 1, len(regular_topics))) if regular_topics else []
colors = list(rainbow_colors) + [(0.5, 0.5, 0.5, 1)] * len(other_topics)

print(rel.round(1))

# 100% stacked bar: one bar per newspaper, segments = topics
ax = rel.T.plot(kind="bar", stacked=True, figsize=(10, 6), color=colors)
ax.set_title("Relative topic counts per newspaper")
ax.set_xlabel("Newspaper")
ax.set_ylabel("Share of articles (%)")
ax.set_ylim(0, 100)
ax.tick_params(axis="x", rotation=0)
ax.legend(title="Topic", bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
plt.tight_layout()
plt.savefig("relative_topic_counts_per_newspaper.png", dpi=300)
plt.show()

