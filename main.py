import os

# Step 1: user input
user_skills = input("Enter your skills (comma seperated): ")

# Clean skills
user_skills = [skill.strip().lower() for skill in user_skills.split(",")]

# Step 2: read roles
with open("skills.txt", "r") as file:
    data = file.readlines()

# Step 3: match skills
print("\nRecommendation Roles:\n")

for line in data:
    line = line.strip()

    # skip empty lines
    if not line:
        continue 

    parts = line.split(":")

    # skip lines with wrong format
    if len(parts) < 2:
        continue 

    role = parts[0].strip()
    skills = parts[1].strip()
    
    skill_list = [s.strip().lower() for s in skills.split(",")]

    match_count = 0

    for skill in user_skills:
        if skill in skill_list:
            match_count += 1

    if match_count > 0:
        print(role, "--> Match Score:", match_count)        