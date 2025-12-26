import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------
# Load data
# -------------------------
print("Working directory:", os.getcwd())
df = pd.read_csv("matches_clean.csv")

# -------------------------
# Drop unnecessary columns
# -------------------------
drop_cols = ["Score"]  # add any others you want to drop
df = df.drop(columns=drop_cols, errors='ignore')  # errors='ignore' avoids crash if column missing

# -------------------------
# Compute KDA
# -------------------------
df["KDA"] = (df["Kill"] + df["Assist"]) / df["Deaths"].replace(0, 1)

# -------------------------
# Emotion columns
# -------------------------
non_emotions = ["PARTICIPANT_ID", "Kill", "Assist", "Deaths", "KDA"]
emotion_cols = [col for col in df.columns if col not in non_emotions]

print("Emotion columns:", emotion_cols)

# -------------------------
# Correlation with KDA
# -------------------------
correlations = df[emotion_cols].corrwith(df["KDA"])

# -------------------------
# Correlation bar chart
# -------------------------
plt.figure()
correlations.plot(kind="bar")
plt.title("Correlation Between Emotions and KDA")
plt.ylabel("Correlation")
plt.xticks(rotation=45, ha="right")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------
# Mean KDA by emotion level
# -------------------------
for emotion in emotion_cols:
    mean_kda = df.groupby(emotion)["KDA"].mean()
    
    plt.figure()
    plt.plot(mean_kda.index, mean_kda.values, marker="o")
    plt.xlabel(f"{emotion}")
    plt.ylabel("Mean KDA")
    plt.title(f"Mean KDA by {emotion} Level")
    plt.xticks(range(1, 8))
    plt.grid(True)
    plt.tight_layout()
    plt.show()
