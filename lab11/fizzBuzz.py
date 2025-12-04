# Aarush Pathuri
# Lab 11
# This program solves the fizz buzz problem using modulus and dictionary approaches

def fizzBuzzModulus(n):
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0 and i % 7 == 0:
            result.append("FizzBuzzBazz")
        elif i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0 and i % 7 == 0:
            result.append("FizzBazz")
        elif i % 5 == 0 and i % 7 == 0:
            result.append("BuzzBazz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        elif i % 7 == 0:
            result.append("Bazz")
        else:
            result.append(str(i))
    return result

def fizzBuzzDict(n):
    result = []
    rules = {3: "Fizz", 5: "Buzz", 7: "Bazz"}
    for i in range(1, n + 1):
        output = ""
        for num, word in rules.items():
            if i % num == 0:
                output = output + word
        if output == "":
            output = str(i)
        result.append(output)
    return result

def main():
    n = int(input("Enter an integer: "))
    
    result1 = fizzBuzzModulus(n)
    print("fizzBuzzModulus result:", result1)
    
    result2 = fizzBuzzDict(n)
    print("fizzBuzzDict result:", result2)

if __name__ == "__main__":
    main()

