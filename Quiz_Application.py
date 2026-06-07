import random

class Question:
    def __init__(self, prompt, options, answer):
        self.prompt = prompt
        self.options = options
        self.answer = answer

    def ask(self):
        print(self.prompt)
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice == self.answer:
                print("✅ Correct!\n")
                return True
            else:
                print("❌ Wrong!\n")
                return False
        except ValueError:
            print("⚠️ Invalid input. Skipping question.\n")
            return False


class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def start(self):
        print("🎮 Welcome to the Quiz Game!\n")
        random.shuffle(self.questions)  # optional randomization
        for q in self.questions:
            if q.ask():
                self.score += 1
        self.show_result()

    def show_result(self):
        print(f"🏆 Final Score: {self.score}/{len(self.questions)}")
        if self.score == len(self.questions):
            print("🎉 Excellent! Perfect score!")
        elif self.score >= len(self.questions) // 2:
            print("👍 Good job, keep practicing!")
        else:
            print("📚 Better luck next time!")


# Example usage
if __name__ == "__main__":
    questions = [
        Question("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], 3),
        Question("Which language is used for web apps?", ["Python", "JavaScript", "C++", "Java"], 2),
        Question("What is 2 + 2?", ["3", "4", "5", "6"], 2),
        Question("Who developed Python?", ["Guido van Rossum", "James Gosling", "Dennis Ritchie", "Bjarne Stroustrup"], 1)
    ]

    quiz = Quiz(questions)
    quiz.start()