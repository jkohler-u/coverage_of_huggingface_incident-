import pandas as pd

df = pd.read_csv("mapped_stage1.csv")

# first column = key, second column = goal key
mapping = pd.read_csv("second_sum.csv", header=None)

# create a dictionary from the mapping DataFrame
# mapping second column = goal key, first column = original key
mapping_dict = {}
for _, row in mapping.iterrows():
    original_keys = row.iloc[0]
    goal_key = row.iloc[1]

    if pd.isna(original_keys) or pd.isna(goal_key):
        continue

    goal_key = str(goal_key).strip().lower()
    keys = [k.strip().lower() for k in str(original_keys).split(",") if k.strip()]
    if goal_key and keys:
        mapping_dict.setdefault(goal_key, []).extend(keys)

# map the keys in the 'mapped_topics' column to their corresponding goal keys
def map_topics(topics):
    if pd.isna(topics):
        return []
    topics_list = [t.strip().lower() for t in str(topics).split(",") if t.strip()]
    mapped_topics = []
    for topic in topics_list:
        for goal_key, keys in mapping_dict.items():
            if topic in keys:
                mapped_topics.append(goal_key)
                break
        else:
            mapped_topics.append(topic)  # keep the original topic if no mapping found
    unique_topics = list(dict.fromkeys(mapped_topics))  # remove duplicates while preserving order
    return ", ".join(unique_topics)

df["final_mapped_topics"] = df["mapped_topics"].apply(map_topics)

# save the updated DataFrame to a new CSV file
df.to_csv("mapped_stage2.csv", index=False)