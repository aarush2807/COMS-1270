# Aarush Pathuri 10-29-2025
# Lab Week 8 - This script uses a text file to remove the non-ASCII characters

def main():
    filename = input("Enter the filename:")
    fileContents = readFile(filename)
    cleanContents = removeNonASCII(fileContents)
    writeNewFile(filename, cleanContents)

def readFile(filename):
    with open(filename) as file:
        contents = file.read()
    return contents

def removeNonASCII(text):
    new = ""
    for char in text:
        if ord(char) < 128:
            new += char
    return new

def writeNewFile(originalFileName, cleanContents):
    if "." in originalFileName:
        name = originalFileName.rsplit(".", 1)[0]
    else:
        name = originalFileName

    newFile = f"{name}_clean.txt"

    with open(newFile, "w") as file:
        file.write(cleanContents)

    print(f"Clean file created: {newFile}")

if __name__ == "__main__":
    main()
