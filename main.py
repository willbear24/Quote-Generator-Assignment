import random

quotes_list = [
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("Two roads diverged in a wood, and I—I took the one less traveled by.", "Robert Frost"),
    ("The only thing we have to fear is fear itself.", "Franklin D. Roosevelt"),
    ("It is during our darkest moments that we must focus to see the light.", "Aristotle"),
    ("Do not go where the path may lead, go instead where there is no path and leave a trail.", "Ralph Waldo Emerson"),
    ("Be the change that you wish to see in the world.", "Mahatma Gandhi"),
    ("In the end, it's not the years in your life that count. It's the life in your years.", "Abraham Lincoln"),
    ("The best way to predict your future is to create it.", "Abraham Lincoln"),
    ("If you tell the truth, you don't have to remember anything.", "Mark Twain"),
    ("It is never too late to be what you might have been.", "George Eliot"),
]


def generate_quote():
    attempts = 0
    remaining_quotes = random.sample(quotes_list, k=len(quotes_list))
    while attempts < 10:
        question = (
            input("Would you like to hear an inspirational quote? (y/n): ")
            .strip()
            .lower()
        )

        attempts += 1

        if question in ("y", "yes"):
            if not remaining_quotes:
                print("No more quotes left to show.")
                break
            text, author = remaining_quotes.pop()
            print(f'"{text}" - {author}')
        elif question in ("n", "no"):
            print("Ok, thanks anyway! Goodbye")
            break
        else:
            print("Please enter y, yes, n, or no")
            continue
    else:
        print("That's all the inspiration I have for today! Goodbye!")
    exit


generate_quote()
