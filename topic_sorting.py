import ast
import pandas as pd
from difflib import SequenceMatcher

df = pd.read_csv("aiDiscourseQuestionnaire.csv")
id_cols = ["id", "newspaper", "annotator", "date", "topics"]
sub = df[id_cols].copy()

# 1) Turn the topic column into real Python lists
#    (handles lists already, stringified lists like "['a', 'b']", and plain strings)
def to_list(x):
    if isinstance(x, (list, tuple, set)):
        return list(x)
    if pd.isna(x):
        return []
    try:
        val = ast.literal_eval(str(x))
        return list(val) if isinstance(val, (list, tuple, set)) else [val]
    except (ValueError, SyntaxError):
        return [t.strip() for t in str(x).split(",") if t.strip()]

def flatten(x):
    if isinstance(x, (list, tuple, set)):
        for item in x:
            yield from flatten(item)
    else:
        yield x

sub["topics"] = sub["topics"].apply(lambda x: list(flatten(to_list(x))))

# 2) Explode: one row per topic
sub = sub.explode("topics", ignore_index=True)
sub["topics"] = sub["topics"].astype(str).str.strip().str.lower()
sub = sub[sub["topics"].ne("") & sub["topics"].ne("nan")]

# modify so there are only unique topic 
sub = sub.drop_duplicates(subset=["topics"]).reset_index(drop=True)

# 3) Fuzzy sort: order the unique topics so that similar strings sit next to each other
#    (greedy nearest-neighbour chain using SequenceMatcher similarity)
def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

remaining = sorted(sub["topics"].unique())
ordered = [remaining.pop(0)]
while remaining:
    current = ordered[-1]
    best = max(remaining, key=lambda t: similarity(current, t))
    remaining.remove(best)
    ordered.append(best)

sub["topics"] = pd.Categorical(sub["topics"], categories=ordered, ordered=True)
sub = sub.sort_values(["topics", "date"]).reset_index(drop=True)

# save as new df
sub.to_csv("ai_discourse_topics_sorted.csv", index=False)
print(sub.head(20))