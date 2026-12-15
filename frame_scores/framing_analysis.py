import numpy as np, pandas as pd

# 20 items x 5 factors, in codebook order (item 1 ... item 20)
L = np.array([
 [ .80,-.11, .10,-.04, .10],   # 1  ability to alleviate
 [ .74,-.22, .12, .01, .10],   # 2  gov responsible
 [ .69, .04,-.02, .00, .09],   # 3  solutions
 [ .67,-.22,-.07, .04, .04],   # 4  individual/group responsible
 [ .43, .14, .26, .01, .02],   # 5  urgent action
 [-.01, .76, .06, .04,-.04],   # 6  human face
 [-.08, .69, .04, .11,-.03],   # 7  feelings
 [-.08, .64, .06,-.02,-.00],   # 8  affected groups
 [-.17, .61,-.02,-.00,-.00],   # 9  personal lives
 [ .04, .60,-.06, .07,-.11],   # 10 visual information
 [ .10, .02, .88,-.02, .01],   # 11 disagreement
 [ .01, .10, .81, .03, .02],   # 12 reproach
 [ .19,-.04, .77,-.04, .06],   # 13 two sides
 [-.02, .01, .29, .06,-.02],   # 14 winners/losers
 [-.01,-.02, .02, .91,-.01],   # 15 moral message
 [-.02, .09, .05, .86,-.03],   # 16 morality/religion
 [ .01, .07, .04, .68,-.03],   # 17 social prescriptions
 [-.01,-.01, .03,-.02, .81],   # 18 financial losses
 [-.11,-.03,-.03,-.01, .73],   # 19 costs
 [ .23,-.11, .03,-.03, .74],   # 20 economic consequences
])
cols = [f"q{i}" for i in range(1, 21)]

df = pd.read_csv("aiDiscourseQuestionnaire.csv")         
item_cols = list(df.columns[-20:])                    # the 20 coded items, by position
id_cols = ["id", "newspaper", "annotator", "date"]
sub = df[id_cols + item_cols].copy()
sub.columns = id_cols + [f"q{i}" for i in range(1, 21)]   # rename to codebook numbering

X = sub[cols].replace({"y": 1, "Y": 1, "n": 0, "N": 0}).fillna(0).astype(float).values

scores = X @ L                            # n_articles x 5 frame scores
sub[["attribution", "human_interest", "conflict", "morality", "economic"]] = scores

# Save the frame scores to a new CSV file
sub.to_csv("ai_discourse_frame_scores.csv", index=False)