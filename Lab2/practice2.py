B = {
    "Name": "Dara",
    "Score": {
        "Math": 90,
        "English": 80,  # replace with the exact board value if different
    },
}

scores = B["Score"]
avg_score = sum(scores.values()) / len(scores)

print("student name: " + B["Name"])
print("Score in average: %.2f" % avg_score)