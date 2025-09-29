import random

class PoetryAgent:
    def __init__(self):
        # Sample poems database
        self.poems = [
            {
                "title": "The Road Not Taken",
                "author": "Robert Frost",
                "lines": [
                    "Two roads diverged in a yellow wood,",
                    "And sorry I could not travel both",
                    "And be one traveler, long I stood",
                    "And looked down one as far as I could",
                    "To where it bent in the undergrowth;",
                    "",
                    "Then took the other, as just as fair,",
                    "And having perhaps the better claim,",
                    "Because it was grassy and wanted wear;",
                    "Though as for that the passing there",
                    "Had worn them really about the same,",
                    "",
                    "And both that morning equally lay",
                    "In leaves no step had trodden black.",
                    "Oh, I kept the first for another day!",
                    "Yet knowing how way leads on to way,",
                    "I doubted if I should ever come back.",
                    "",
                    "I shall be telling this with a sigh",
                    "Somewhere ages and ages hence:",
                    "Two roads diverged in a wood, and I—",
                    "I took the one less traveled by,",
                    "And that has made all the difference."
                ]
            },
            {
                "title": "Stopping by Woods on a Snowy Evening",
                "author": "Robert Frost",
                "lines": [
                    "Whose woods these are I think I know.",
                    "His house is in the village though;",
                    "He will not see me stopping here",
                    "To watch his woods fill up with snow.",
                    "",
                    "My little horse must think it queer",
                    "To stop without a farmhouse near",
                    "Between the woods and frozen lake",
                    "The darkest evening of the year.",
                    "",
                    "He gives his harness bells a shake",
                    "To ask if there is some mistake.",
                    "The only other sound’s the sweep",
                    "Of easy wind and downy flake.",
                    "",
                    "The woods are lovely, dark and deep,",
                    "But I have promises to keep,",
                    "And miles to go before I sleep,",
                    "And miles to go before I sleep."
                ]
            }
        ]

    def greet(self):
        return "📜 Hello! I am your Poetry Agent. Ready to inspire your day with poems."

    def get_random_poem(self):
        poem = random.choice(self.poems)
        title = poem["title"]
        author = poem["author"]
        lines = "\n".join(poem["lines"])
        return f"📖 {title} by {author}\n\n{lines}"

    def get_poem_by_title(self, title_keyword):
        for poem in self.poems:
            if title_keyword.lower() in poem["title"].lower():
                lines = "\n".join(poem["lines"])
                return f"📖 {poem['title']} by {poem['author']}\n\n{lines}"
        return f"No poem found with title containing '{title_keyword}'."

    def get_poems_by_author(self, author_keyword):
        results = [p for p in self.poems if author_keyword.lower() in p["author"].lower()]
        if results:
            poem = random.choice(results)
            lines = "\n".join(poem["lines"])
            return f"📖 {poem['title']} by {poem['author']}\n\n{lines}"
        return f"No poems found by author '{author_keyword}'."


def main():
    agent = PoetryAgent()
    print(agent.greet())

    while True:
        print("\n=== Poetry Agent Menu ===")
        print("1. Random Poem")
        print("2. Poem by Title")
        print("3. Poem by Author")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n" + agent.get_random_poem())

        elif choice == "2":
            title = input("Enter keyword in poem title: ").strip()
            print("\n" + agent.get_poem_by_title(title))

        elif choice == "3":
            author = input("Enter author name: ").strip()
            print("\n" + agent.get_poems_by_author(author))

        elif choice == "4":
            print("Goodbye! 📜")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
