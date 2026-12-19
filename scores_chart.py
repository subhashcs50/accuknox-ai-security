import requests
import matplotlib.pyplot as plt

# Example endpoint (if unreachable, fallback mock JSON is used)
API_URL = "https://jsonplaceholder.typicode.com/users"

def get_student_scores():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()
        users = response.json()[:5]  # Take first 5 students
        # Pair API names with sample test scores
        sample_scores = [84, 91, 76, 88, 79]
        return [{"name": u["name"].split()[0], "score": s} for u, s in zip(users, sample_scores)]
    except requests.RequestException:
        return [
            {"name": "Aarav", "score": 84},
            {"name": "Diya", "score": 91},
            {"name": "Rohan", "score": 76},
            {"name": "Meera", "score": 88},
            {"name": "Kabir", "score": 79},
        ]

def main():
    students = get_student_scores()
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    avg_score = sum(scores) / len(scores)
    print(f"Student Scores: {students}")
    print(f"Average Score: {avg_score:.2f}")

    # Create bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(names, scores, color="steelblue")
    plt.axhline(avg_score, color="red", linestyle="--", label=f"Average ({avg_score:.1f})")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()
    plt.tight_layout()

    # Save image for your submission document
    plt.savefig("student_scores.png")
    print("Chart saved as student_scores.png")

if __name__ == "__main__":
    main()