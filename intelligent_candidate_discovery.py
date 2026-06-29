import pandas as pd

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("candidates.csv")

# -----------------------------
# Job Requirements
# -----------------------------
required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Power BI"
]

preferred_location = "Bangalore"

# -----------------------------
# Education Scores
# -----------------------------
education_score = {
    "B.Tech": 10,
    "M.Tech": 15,
    "PhD": 20
}

# -----------------------------
# Skill Matching Score
# -----------------------------
def calculate_skill_score(skill_string):

    skills = [x.strip() for x in skill_string.split(",")]

    score = 0

    for skill in required_skills:
        if skill in skills:
            score += 15

    return score

# -----------------------------
# Calculate Candidate Score
# -----------------------------
scores = []

for index, row in df.iterrows():

    total = 0

    # Skills
    total += calculate_skill_score(row["Skills"])

    # Experience
    total += row["Experience"] * 5

    # Education
    total += education_score.get(row["Education"], 0)

    # Certifications
    total += row["Certifications"] * 3

    # Preferred Location Bonus
    if row["Location"] == preferred_location:
        total += 10

    scores.append(total)

df["Score"] = scores

# -----------------------------
# Rank Candidates
# -----------------------------
df = df.sort_values(by="Score", ascending=False)

df["Rank"] = range(1, len(df)+1)

# Rearrange Columns
df = df[
    [
        "Rank",
        "Candidate_ID",
        "Name",
        "Score",
        "Experience",
        "Education",
        "Certifications",
        "Location",
        "Skills"
    ]
]

# -----------------------------
# Save Output
# -----------------------------
output_file = "Ranked_Candidates.xlsx"

df.to_excel(output_file, index=False)

print("\nCandidate Ranking Completed!")

print(df)

print("\nExcel file saved as:", output_file)