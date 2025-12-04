import random

def main():
    
    sentence = input("Enter a complete sentence: ")
    words = sentence.split()
    
    wordmap = {}
    uniquewords = []
    for word in words:
        if word not in uniquewords:
            uniquewords.append(word)
            
    for word in uniquewords:
        replacement = random.choice(words)
        wordmap[word] = replacement
        
    print("Word swap dictionary:")
    print(wordmap)
    
    scrambledwords = []
    for word in words:
        scrambledwords.append(wordmap[word])
        
    scrambledsentence = " ".join(scrambledwords)
    print("Scrambled sentence:")
    print(scrambledsentence)
    
if __name__ == "__main__":
    main()