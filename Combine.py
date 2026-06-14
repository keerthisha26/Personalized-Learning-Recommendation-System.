import pandas as pd

# Coursera
coursera = pd.read_csv("Coursera.csv")
coursera = coursera.rename(columns={
    "course": "course_name"
})
coursera["platform"] = "Coursera"

# edX
edx = pd.read_csv("edx.csv")
edx = edx.rename(columns={
    "title": "course_name",
    "associatedskills": "skills"
})
edx["platform"] = "edX"

# Udemy
udemy = pd.read_csv("Udemy.csv")
udemy = udemy.rename(columns={
    "title": "course_name",
    "description": "skills"
})
udemy["platform"] = "Udemy"

# Skillshare
skillshare = pd.read_csv("skillshare.csv")
skillshare = skillshare.rename(columns={
    "title": "course_name"
})
skillshare["skills"] = ""
skillshare["level"] = "Not Specified"
skillshare["platform"] = "Skillshare"

coursera = coursera[["course_name", "skills", "level", "platform", "rating"]]

edx["rating"] = "Not Available"
edx = edx[["course_name", "skills", "level", "platform", "rating"]]

udemy = udemy[["course_name", "skills", "level", "platform", "rating"]]

skillshare["rating"] = "Not Available"
skillshare = skillshare[["course_name", "skills", "level", "platform", "rating"]]


df = pd.concat(
    [coursera, edx, udemy, skillshare],
    ignore_index=True
)

print(df.head())
print("\nTotal Courses:", len(df))


df.to_csv("combined_courses.csv", index=False)

print("Dataset Combined Successfully!")
