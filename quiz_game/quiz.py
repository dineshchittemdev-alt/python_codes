QUESTIONS = [
    {"q": "What is the capital of France?", "options": ["Paris", "Berlin", "Rome", "Madrid"], "a": 1},
    {"q": "Which language is used for data science?", "options": ["Python", "HTML", "CSS", "JavaScript"], "a": 1},
]

def main():
    score = 0
    for item in QUESTIONS:
        print(item["q"])
        for idx, opt in enumerate(item["options"], start=1):
            print(f" {idx}. {opt}")
        answer = input("Your answer: ")
        if answer.isdigit() and int(answer) == item["a"]:
            score += 1
            print("Correct!
")
        else:
            print("Wrong.
")
    print(f"Final score: {score}/{len(QUESTIONS)}")

if __name__ == "__main__":
    main()
