import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("aiDiscourseQuestionnaire.csv")  # adjust the path

# Parse dates (dayfirst=True for dd.mm.yyyy style; remove it if your dates are ISO or US format)
def parse_date(s):
    s = str(s).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%y", "%d.%m.%Y"):  # ISO, dd.mm.yy, dd.mm.yyyy
        try:
            return pd.to_datetime(s, format=fmt)
        except ValueError:
            pass
    return pd.NaT

df["date"] = df["date"].apply(parse_date)
df = df.dropna(subset=["date", "newspaper", "section"])

# Optional: drop rows flagged as duplicates
# df = df[df["Duplicate"] != True]

newspapers = sorted(df["newspaper"].unique())

# ---- Plot 1: articles per date, colored by newspaper ----
counts = (
    df.groupby(["date", "newspaper"])
      .size()
      .unstack(fill_value=0)
      .sort_index()
)

fig1, ax1 = plt.subplots(figsize=(12, 6))
for paper in newspapers:
    if paper in counts.columns:
        ax1.plot(counts.index, counts[paper], marker="o", linestyle="none", label=paper)

ax1.set_title("Articles by Date")
ax1.set_xlabel("Date")
ax1.set_ylabel("Number of articles")
ax1.legend(title="Newspaper")
ax1.grid(alpha=0.3)
fig1.autofmt_xdate()
plt.tight_layout()
plt.savefig("articles_by_date.png", dpi=300)


# ---- Plot 2: section counts, one subplot per newspaper ----
fig2, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

for ax, paper in zip(axes, newspapers):
    sub = df[df["newspaper"] == paper]
    section_counts = sub["section"].value_counts().sort_values(ascending=False)
    section_counts.plot(kind="bar", ax=ax, color="steelblue")
    ax.set_title(paper)
    ax.set_xlabel("Section")
    ax.set_ylabel("Number of articles")
    ax.tick_params(axis="x", rotation=45)

# Hide unused subplots if there are fewer than 4 newspapers
for ax in axes[len(newspapers):]:
    ax.set_visible(False)

fig2.suptitle("Section Counts per Newspaper")
plt.tight_layout()
plt.savefig("section_counts.png", dpi=300)

plt.show()