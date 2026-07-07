# AI Recommendation System

movies = {
    "Action": [
        "Avengers",
        "Batman",
        "Mission Impossible"
    ],
    "Comedy": [
        "3 Idiots",
        "Golmaal",
        "Welcome"
    ],
    "Horror": [
        "The Conjuring",
        "Annabelle",
        "IT"
    ],
    "Romance": [
        "Titanic",
        "The Notebook",
        "La La Land"
    ]
}

print("===== AI Recommendation System =====")
print()

print("Available Categories:")
for category in movies:
    print("-", category)

choice = input("\nEnter your favorite category: ").title()

if choice in movies:
    print("\nRecommended Movies:")
    for movie in movies[choice]:
        print("✓", movie)
else:
    print("\nSorry! Category not found.")


