import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


df = pd.read_csv("combined_courses.csv")
df["course_name"] = df["course_name"].fillna("")
df["skills"] = df["skills"].fillna("")
df["level"] = df["level"].fillna("Not Specified")

df = df.astype(str)




df["content"] = df["course_name"] + " " + df["skills"] + " " + df["level"]


tfidf = TfidfVectorizer(stop_words="english")
matrix = tfidf.fit_transform(df["content"])


similarity = cosine_similarity(matrix)

def recommend(course_name):
    try:
        idx = df[df["course_name"].str.lower() == course_name.lower()].index[0]

        scores = list(enumerate(similarity[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)

        print("\nTop 5 Recommended Courses:\n")

        count = 0
        for i in scores[1:]:
            print(
    f"\nCourse : {df.iloc[i[0]]['course_name']}"
    f"\nPlatform : {df.iloc[i[0]]['platform']}"
    f"\nLevel : {df.iloc[i[0]]['level']}"
    f"\nRating : {df.iloc[i[0]]['rating']}"
)
            

            count += 1
            if count == 5:
                break

    except:
        print("Course not found!")

course = input("Enter Course Name: ")
recommend(course)
