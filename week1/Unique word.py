#Unique word
import string

def get_unique_words(sentence):
    cleaned = sentence.translate(str.maketrans("", "", string.punctuation)).lower() 
    unique_words = sorted(set(cleaned.split()))
    return unique_words

def main():
    sentence = input("Enter a sentence: ").strip()

    if not sentence:
        print("Empty input")
        return
    words = get_unique_words(sentence)

    if not words:
        print("Not found")
    else:
        print("\nUnique words in alphabetical order:")
        for word in words:
            print(word)

if __name__ == "__main__": 
    main()
