import pandas as pd

df = pd.read_csv("ai_discourse_topics_sorted.csv")

# first column = goal key, second columnf = list of keys to be mapped to the goal key
mapping = pd.read_csv("first_sum.csv", header=None)

# create a dictionary from the mapping DataFrame
mapping_dict = {}
for _, row in mapping.iterrows():
    goal_key = row[0].strip().lower()
    keys = [k.strip().lower() for k in str(row[1]).split(",") if k.strip()]
    mapping_dict[goal_key] = keys
    
# map the keys in the 'topics' column to their corresponding goal keys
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

df["mapped_topics"] = df["topics"].apply(map_topics)

# save the updated DataFrame to a new CSV file
df.to_csv("mapped_stage1.csv", index=False)