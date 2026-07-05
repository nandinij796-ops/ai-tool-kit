from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# Dataset
# -----------------------------
items = [
    {"name": "Python Course", "tags": "python programming coding backend"},
    {"name": "Java Course", "tags": "java programming backend coding"},
    {"name": "Web Development", "tags": "html css javascript frontend web"},
    {"name": "Machine Learning", "tags": "python ai machine learning data"},
    {"name": "Data Science", "tags": "python data analytics statistics"},
    {"name": "Android Development", "tags": "java kotlin android mobile"},
    {"name": "Graphic Design", "tags": "photoshop illustrator design creative"},
    {"name": "Video Editing", "tags": "premiere editing video creative"},
    {"name": "Cyber Security", "tags": "security ethical hacking network"},
    {"name": "Cloud Computing", "tags": "aws cloud devops server"}
]

# -----------------------------
# User Input (Step 1: Ingestion)
# -----------------------------
print("===== AI Recommendation System =====")

interest1 = input("Enter Interest 1: ").lower().strip()
interest2 = input("Enter Interest 2: ").lower().strip()
interest3 = input("Enter Interest 3: ").lower().strip()

if not interest1 or not interest2 or not interest3:
    print("Please enter all 3 interests.")
    exit()

user_profile = f"{interest1} {interest2} {interest3}"

# -----------------------------
# Step 2: TF-IDF Vectorization
# -----------------------------
documents = [user_profile]

for item in items:
    documents.append(item["tags"])

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)

# -----------------------------
# Step 3: Cosine Similarity
# -----------------------------
user_vector = vectors[0]
item_vectors = vectors[1:]

scores = cosine_similarity(user_vector, item_vectors).flatten()

# -----------------------------
# Step 4: Ranking
# -----------------------------
results = []

for i, score in enumerate(scores):
    results.append((items[i]["name"], score))

results.sort(key=lambda x: x[1], reverse=True)

# -----------------------------
# Step 5: Top-N Recommendation
# -----------------------------
print("\n===== Top 3 Recommendations =====\n")

for name, score in results[:3]:
    print(f"{name}")
    print(f"Match Percentage : {score * 100:.2f}%")
    print("-" * 35)
    