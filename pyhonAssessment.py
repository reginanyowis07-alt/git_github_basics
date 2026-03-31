import re
from collections import Counter

def read_article(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error. The file'{filename}' was not found.")
        return
    
def count_specific_word(text, targert_word):
    # Convert both text and target to lower case for case-sensitive counting
    count = text.lower().count(targert_word.lower())
    return count

def identify_most_common_word(text):
    # Use Regex to find all words
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return "None", 0
    # Use counter to count frequent words
    word_counts = Counter(words)
    
    # Find the most common word
    most_common = word_counts.most_common(1)
    if most_common:
        return most_common[0][0],
    return "None", 0

def calculate_average_word_length(text):
    # Use Regex to extract only words(ignoring punctuation)
    words = re.findall(r'\b\w+\b', text)
    if not words:
        return 0.0
    total_length = 0
    word_count = 0
    
    # Use for loop to iterate through words
    for word in words:
        total_length += len(word)
        word_count += 1
    average = total_length / word_count
    return average

def count_paragraphs(text):
    # Split text by double newlines(indicating paragraph breaks)
    paragraphs = text.split('\n\n')
    # Remove any empty strings that may result to a new line
    valid_paragraphs = [p for p in paragraphs if p.strip()]
    return len(valid_paragraphs)

def count_sentences(text):
    sentence_endings = ['.', '!', '?']
    count = 0
    # Iterate through the text
    for char in text:
        if char in sentence_endings:
            count += 1
    return count

def main():
    # Assuming the file is named 'news_article.txt'
    # Can change the filenameto match a specific file
    # # Read the news article
    filename = "news_article.txt"  # or your actual filename
try:
    with open('filename', 'r', encoding='utf-8') as file:
        article_text = file.read()
except FileNotFoundError:
    print(f"Error: {'filename'} not found!")
    article_text = ""
        
# Main Menu
while True:
    print("\n Text Analysis Menu")
    print("1. Count Specific Word")
    print("2. Identify Most Common Word")
    print("3. Calculate Average Word Length")
    print("4. Count Number of Paragraphs")
    print("5. Count Number of Sentences")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")
    
        
    
    if choice == '1':
            target = input("Enter the word to search for: ")
            count = count_specific_word(article_text, target)
            print(f"The word '{target}' appears {count} times.")
            
    elif choice == '2':
            word, freq = identify_most_common_word(article_text)
            print(f"The most common word is '{word}' (appearing {freq} times).")
            
    elif choice == '3':
            avg_len = calculate_average_word_length(article_text)
            print(f"The average word length is {avg_len:.2f} characters.")
            
    elif choice == '4':
            para_count = count_paragraphs(article_text)
            print(f"There are {para_count} paragraphs in the text.")
            
    elif choice == '5':
            sent_count = count_sentences(article_text)
            print(f"There are {sent_count} sentences in the text.")
            
    elif choice == '6':
            print("Exiting program.")
            break
            
    else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()