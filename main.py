# ==============================
# STEP 2: DATA CREATION
# ==============================

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n = 500

regions = ["North", "South", "East", "West"]
age_groups = ["18-25", "26-35", "36-50"]
genders = ["Male", "Female"]

question = "Which product do you prefer?"
choices = ["Option A", "Option B", "Option C"]

start_date = datetime.now() - timedelta(days=30)
dates = [start_date + timedelta(days=np.random.randint(0, 30)) for _ in range(n)]

data = pd.DataFrame({
    "Respondent_ID": range(1, n+1),
    "Date": dates,
    "Region": np.random.choice(regions, n),
    "Age_Group": np.random.choice(age_groups, n),
    "Gender": np.random.choice(genders, n),
    "Question": question,
    "Choice": np.random.choice(choices, n)
})

# Add bias
for i in range(len(data)):
    if data.loc[i, "Region"] == "North":
        data.loc[i, "Choice"] = np.random.choice(
            ["Option A", "Option B", "Option C"],
            p=[0.6, 0.2, 0.2]
        )

data.to_csv("data/poll_data.csv", index=False)

print("\nDataset Created\n")


# ==============================
# STEP 3: DATA CLEANING
# ==============================

df = pd.read_csv("data/poll_data.csv")

print("\nInitial Data:\n", df.head())

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df["Date"] = pd.to_datetime(df["Date"])

df["Region"] = df["Region"].str.title()
df["Gender"] = df["Gender"].str.title()
df["Choice"] = df["Choice"].str.title()

df.to_csv("data/cleaned_poll_data.csv", index=False)

print("\nData Cleaned\n")


# ==============================
# STEP 4: EDA
# ==============================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Style for better visuals
sns.set(style="whitegrid")

# ----------------------------
# LOAD CLEAN DATA
# ----------------------------
df = pd.read_csv("data/cleaned_poll_data.csv")

print("\nEDA with Visualization Started...\n")

# ----------------------------
# 1. CHOICE DISTRIBUTION (BAR)
# ----------------------------
plt.figure()
choice_counts = df["Choice"].value_counts()

choice_counts.plot(kind="bar")
plt.title("Overall Choice Distribution")
plt.xlabel("Choices")
plt.ylabel("Number of Votes")

plt.savefig("outputs/choice_bar_chart.png")
plt.close()

print("Saved: choice_bar_chart.png")

# ----------------------------
# 2. CHOICE SHARE (PIE)
# ----------------------------
plt.figure()
choice_counts.plot(kind="pie", autopct='%1.1f%%')

plt.title("Vote Share (%)")
plt.ylabel("")

plt.savefig("outputs/choice_pie_chart.png")
plt.close()

print("Saved: choice_pie_chart.png")

# ----------------------------
# 3. REGION-WISE DISTRIBUTION
# ----------------------------
plt.figure()

region_choice = pd.crosstab(df["Region"], df["Choice"])
region_choice.plot(kind="bar", stacked=True)

plt.title("Region-wise Choice Distribution")
plt.xlabel("Region")
plt.ylabel("Votes")

plt.savefig("outputs/region_stacked_chart.png")
plt.close()

print("Saved: region_stacked_chart.png")

# ----------------------------
# 4. HEATMAP (REGION %)
# ----------------------------
plt.figure()

region_percent = pd.crosstab(df["Region"], df["Choice"], normalize="index") * 100

sns.heatmap(region_percent, annot=True)

plt.title("Region-wise Percentage (%)")

plt.savefig("outputs/region_heatmap.png")
plt.close()

print("Saved: region_heatmap.png")

# ----------------------------
# 5. GENDER VS CHOICE
# ----------------------------
plt.figure()

gender_choice = pd.crosstab(df["Gender"], df["Choice"])
gender_choice.plot(kind="bar")

plt.title("Gender vs Choice")
plt.xlabel("Gender")
plt.ylabel("Votes")

plt.savefig("outputs/gender_chart.png")
plt.close()

print("Saved: gender_chart.png")

# ----------------------------
# 6. AGE GROUP ANALYSIS
# ----------------------------
plt.figure()

age_choice = pd.crosstab(df["Age_Group"], df["Choice"])
age_choice.plot(kind="bar")

plt.title("Age Group vs Choice")
plt.xlabel("Age Group")
plt.ylabel("Votes")

plt.savefig("outputs/age_group_chart.png")
plt.close()

print("Saved: age_group_chart.png")

# ----------------------------
# 7. TIME TREND
# ----------------------------
plt.figure()

df["Date"] = pd.to_datetime(df["Date"])
trend = df.groupby(df["Date"].dt.date)["Choice"].count()

trend.plot()

plt.title("Responses Over Time")
plt.xlabel("Date")
plt.ylabel("Number of Responses")

plt.xticks(rotation=45)

plt.savefig("outputs/time_trend.png")
plt.close()

print("Saved: time_trend.png")

# ----------------------------
# FINAL INSIGHT
# ----------------------------
winner = choice_counts.idxmax()
print(f"\n🔥 Leading Option: {winner}")

# ----------------------------
# 8. ADVANCED ANALYSIS
# ----------------------------

print("\n========== ADVANCED ANALYSIS ==========\n")

# Overall Winner
overall_winner = df["Choice"].value_counts().idxmax()
print(f"🏆 Overall Winning Option: {overall_winner}")

# ----------------------------
# REGION-WISE WINNER
# ----------------------------
print("\n🌍 Region-wise Winners:")

region_winner = df.groupby("Region")["Choice"].agg(lambda x: x.value_counts().idxmax())

for region, winner in region_winner.items():
    print(f"{region}: {winner}")

# ----------------------------
# GENDER-WISE WINNER
# ----------------------------
print("\n🧑 Gender-wise Winners:")

gender_winner = df.groupby("Gender")["Choice"].agg(lambda x: x.value_counts().idxmax())

for gender, winner in gender_winner.items():
    print(f"{gender}: {winner}")

# ----------------------------
# AGE GROUP WINNER
# ----------------------------
print("\n👥 Age Group Winners:")

age_winner = df.groupby("Age_Group")["Choice"].agg(lambda x: x.value_counts().idxmax())

for age, winner in age_winner.items():
    print(f"{age}: {winner}")

# ----------------------------
# STRONGEST REGION DETECTION
# ----------------------------
print("\n🔥 Strongest Region for Winning Option:")

winning_data = df[df["Choice"] == overall_winner]
strong_region = winning_data["Region"].value_counts().idxmax()

print(f"{overall_winner} is strongest in {strong_region}")

# ----------------------------
# PERCENTAGE SHARE (IMPORTANT)
# ----------------------------
vote_percent = (df["Choice"].value_counts(normalize=True) * 100).round(2)

print("\n📊 Vote Share (%):")
print(vote_percent)

# ----------------------------
# AUTOMATED INSIGHT GENERATION
# ----------------------------
print("\n========== KEY INSIGHTS ==========\n")

# Insight 1
print(f"1️⃣ {overall_winner} is leading overall with {vote_percent[overall_winner]}% votes.")

# Insight 2
print(f"2️⃣ {overall_winner} performs strongest in {strong_region} region.")

# Insight 3
top_gender = gender_winner.value_counts().idxmax()
print(f"3️⃣ {top_gender} demographic shows strong preference trends.")

# Insight 4
top_age = age_winner.value_counts().idxmax()
print(f"4️⃣ Age group {top_age} shows dominant voting behavior.")

# Insight 5
least_option = vote_percent.idxmin()
print(f"5️⃣ {least_option} is the least preferred option.")

print("\n=================================\n")
# ----------------------------
# 9. FINAL REPORT GENERATION
# ----------------------------

print("\n========== FINAL INSIGHTS REPORT ==========\n")

# Overall stats
total_responses = len(df)
vote_percent = (df["Choice"].value_counts(normalize=True) * 100).round(2)
top_choice = vote_percent.idxmax()
least_choice = vote_percent.idxmin()

# Region analysis
region_percent = pd.crosstab(df["Region"], df["Choice"], normalize="index") * 100
top_region = region_percent[top_choice].idxmax()

# Gender trend
gender_percent = pd.crosstab(df["Gender"], df["Choice"], normalize="index") * 100
top_gender = gender_percent[top_choice].idxmax()

# Age trend
age_percent = pd.crosstab(df["Age_Group"], df["Choice"], normalize="index") * 100
top_age = age_percent[top_choice].idxmax()

# ----------------------------
# PRINT REPORT
# ----------------------------

print(f"📊 Total Responses Collected: {total_responses}")

print(f"\n🏆 {top_choice} is the most preferred option with {vote_percent[top_choice]}% votes.")

print(f"\n📉 {least_choice} is the least preferred option.")

print(f"\n🌍 {top_choice} is most popular in {top_region} region.")

print(f"\n🧑 {top_gender} respondents prefer {top_choice} the most.")

print(f"\n👥 Age group {top_age} shows highest preference for {top_choice}.")

print("\n💡 BUSINESS INSIGHTS:")

print(f"""
- Focus marketing efforts on {top_region} region.
- Target {top_age} age group for maximum engagement.
- Improve features of {least_choice} to increase adoption.
- Leverage popularity of {top_choice} for promotions.
""")

print("\n==========================================\n")
