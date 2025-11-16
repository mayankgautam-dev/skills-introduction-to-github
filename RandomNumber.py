import random

def random_number_generator():
    print("=== Random Number Generator ===")

    try:
        lower = int(input("Enter lower limit: "))
        upper = int(input("Enter upper limit: "))

        if lower >= upper:
            print("Lower limit must be less than upper limit.")
            return

        number = random.randint(lower, upper)
        print(f"\n🎲 Generated Number: {number}")

    except ValueError:
        print("Please enter valid numbers.")

if __name__ == "__main__":
    random_number_generator()
