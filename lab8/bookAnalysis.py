# Aarush Pathuri
# bookAnalysis.py - Analyzes a book file and outputs word count analysis
def analyzeBook(filename):
    count = {}
    with open(filename) as f:
        for line in f:
            for word in line.split():
                word = word.replace('.', '').replace(',', '').replace(';', '').replace(':', '').replace('?', '').replace('!', '').replace('(', '').replace(')', '').replace('[', '').replace(']', '').replace('{', '').replace('}', '').replace('"', '').replace("'", '')
                word = word.lower()
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
    return count

def outputAnalysis(count, filename):
    if filename.endswith('.txt'):
        title = filename[:-4]
    else:
        title = filename
    output_file = title + '_analysis.txt'
    with open(output_file) as out:
        for word in sorted(count.keys()):
            out.write(word + " " + str(count[word]) + "\n")
    print(f"Word count analysis saved to {output_file}")

def main():
    filename = input("What is your filename: ")
    wordCounts = analyzeBook(filename)
    outputAnalysis(wordCounts, filename)

if __name__ == "__main__":
    main()