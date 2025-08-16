def text_count():
    # Allow user to input a text

    text = input("Enter your text: ")

    # Count characters (including spaces)

    characters = len(text)

    # Count words

    words = len(text.split())

    # Count sentences

    sentences = text.count('.') + text.count('!') + text.count('?')

    # Show results

    print("characters:", characters)
    print("Words:",words)
    print("Sentence",sentences)

text_count()
