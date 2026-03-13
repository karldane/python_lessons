# ============================================================
# PYTHON LEARNING CHALLENGES FOR BEGINNERS
# ============================================================
# 
# HOW TO USE THIS FILE:
# 1. Look at each challenge below (Challenge 1, Challenge 2, etc.)
# 2. Read the comment to understand what the function should do
# 3. Replace "pass" with your code
# 4. Save the file
# 5. Run: python python_learning_challenges.py
# 6. See your score and keep trying until you get them all!
#
# TIPS:
# - Don't worry if you don't get them all first try - that's how we learn!
# - Use Google or ask for help if you're stuck
# - The test output will tell you what your function returned vs what it should return
#
# ============================================================


# ============================================================
# CHALLENGE 1: Return a number
# ============================================================
# Write a function that returns the number 42
def challenge_1():
    # Your code here - replace "pass" with "return 42"
    pass


# ============================================================
# CHALLENGE 2: Return a string
# ============================================================
# Write a function that returns the text "Hello, World!"
def challenge_2():
    # Your code here - remember to use quotes around text
    pass


# ============================================================
# CHALLENGE 3: Add two numbers
# ============================================================
# Write a function that takes two numbers and returns their sum
# The function receives: num1 and num2
# Example: if num1 is 3 and num2 is 5, return 8
def challenge_3(num1, num2):
    # Your code here - use the + symbol to add
    pass


# ============================================================
# CHALLENGE 4: Check if a number is positive
# ============================================================
# Write a function that returns True if the number is greater than 0
# Returns False if the number is 0 or negative
# Use an if statement!
def challenge_4(number):
    # Your code here - use: if number > 0:
    pass


# ============================================================
# CHALLENGE 5: Check if two strings are equal
# ============================================================
# Write a function that returns True if word1 is the same as word2
# Returns False if they are different
# Example: "cat" and "cat" should return True
# Example: "cat" and "dog" should return False
def challenge_5(word1, word2):
    # Your code here - use == to check if things are equal
    pass


# ============================================================
# CHALLENGE 6: Return the length of a list
# ============================================================
# Write a function that returns how many items are in the list
# Example: [1, 2, 3] has a length of 3
# Use the len() function!
def challenge_6(items):
    # Your code here - len(items)
    pass


# ============================================================
# CHALLENGE 7: Return the first item
# ============================================================
# Write a function that returns the first item in the list
# Example: if items is ["apple", "banana", "cherry"], return "apple"
# Remember: Python starts counting at 0, so the first item is at position 0
def challenge_7(items):
    # Your code here - items[0]
    pass


# ============================================================
# CHALLENGE 8: Return the last item
# ============================================================
# Write a function that returns the last item in the list
# Example: if items is ["apple", "banana", "cherry"], return "cherry"
# Hint: You can use -1 to get the last item!
def challenge_8(items):
    # Your code here - items[-1]
    pass


# ============================================================
# CHALLENGE 9: Sum all numbers in a list
# ============================================================
# Write a function that adds up all the numbers in the list and returns the total
# Example: [1, 2, 3, 4] should return 10
# Use a for loop OR the sum() function!
def challenge_9(numbers):
    # Your code here
    pass


# ============================================================
# CHALLENGE 10: Count down from a number
# ============================================================
# Write a function that counts down from 'start' to 1
# Return a list of all the numbers
# Example: if start is 5, return [5, 4, 3, 2, 1]
# Use a for loop and range()!
def challenge_10(start):
    # Your code here - create an empty list, add numbers to it, return it
    pass


# ============================================================
# CHALLENGE 11: Find the biggest number
# ============================================================
# Write a function that returns the largest number in the list
# Example: [3, 7, 2, 9, 1] should return 9
# Use the max() function!
def challenge_11(numbers):
    # Your code here - max(numbers)
    pass


# ============================================================
# CHALLENGE 12: Find the smallest number
# ============================================================
# Write a function that returns the smallest number in the list
# Example: [3, 7, 2, 9, 1] should return 1
# Use the min() function!
def challenge_12(numbers):
    # Your code here - min(numbers)
    pass


# ============================================================
# CHALLENGE 13: Sort a list (small to big)
# ============================================================
# Write a function that returns the list sorted from smallest to largest
# Example: [3, 1, 4, 1, 5] should return [1, 1, 3, 4, 5]
# Use the sorted() function!
def challenge_13(numbers):
    # Your code here - sorted(numbers)
    pass


# ============================================================
# CHALLENGE 14: Reverse a list
# ============================================================
# Write a function that returns the list in reverse order
# Example: [1, 2, 3, 4, 5] should return [5, 4, 3, 2, 1]
# Use the reverse() method or slicing [::-1]!
def challenge_14(items):
    # Your code here - items[::-1]
    pass


# ============================================================
# CHALLENGE 15: Check if an item is in a list
# ============================================================
# Write a function that returns True if 'item' is in the list
# Returns False if it's not in the list
# Example: (["apple", "banana"], "apple") should return True
# Use the 'in' keyword!
def challenge_15(items, item):
    # Your code here - "if item in items:"
    pass


# ============================================================
# CHALLENGE 16: Double each number
# ============================================================
# Write a function that returns a new list with each number doubled
# Example: [1, 2, 3] should return [2, 4, 6]
# Use a for loop!
def challenge_16(numbers):
    # Your code here - create empty list, loop through numbers, add number*2
    pass


# ============================================================
# CHALLENGE 17: Count the letter 'a'
# ============================================================
# Write a function that counts how many times the letter 'a' appears in the text
# Example: "banana" should return 3
# Use a for loop or the count() method!
def challenge_17(text):
    # Your code here - text.count('a')
    pass


# ============================================================
# CHALLENGE 18: FizzBuzz - Classic Programming Problem!
# ============================================================
# Write a function that returns:
#   - "Fizz" if the number is divisible by 3
#   - "Buzz" if the number is divisible by 5
#   - "FizzBuzz" if divisible by both 3 and 5
#   - The number itself (as a string) if none of the above
# Example: 3 -> "Fizz", 5 -> "Buzz", 15 -> "FizzBuzz", 7 -> "7"
# Use % to check divisibility (number % 3 == 0 means divisible by 3)
def challenge_18(number):
    # Your code here
    # Hint: Check for FizzBuzz FIRST, then Fizz, then Buzz
    pass


# ============================================================
# CHALLENGE 19: Sum of even numbers only
# ============================================================
# Write a function that returns the sum of only the even numbers in the list
# Even numbers are divisible by 2 (number % 2 == 0)
# Example: [1, 2, 3, 4, 5, 6] should return 12 (because 2+4+6=12)
def challenge_19(numbers):
    # Your code here - loop through, check if even, add to total
    pass


# ============================================================
# CHALLENGE 20: Remove duplicates
# ============================================================
# Write a function that returns a list with all duplicates removed
# Keep only the first occurrence of each item
# Example: [1, 2, 2, 3, 3, 3] should return [1, 2, 3]
# Hint: You can use a set, or a loop with a new list!
def challenge_20(items):
    # Your code here
    pass


# ============================================================
# TEST RUNNER - DO NOT EDIT BELOW THIS LINE
# ============================================================
# This part runs all the tests and shows the score!
# Just run: python python_learning_challenges.py
# ============================================================

def run_tests():
    """Run all challenge tests and display results"""
    
    # Define all test cases
    tests = [
        {
            "name": "Return a number",
            "func": challenge_1,
            "args": [],
            "expected": 42
        },
        {
            "name": "Return a string",
            "func": challenge_2,
            "args": [],
            "expected": "Hello, World!"
        },
        {
            "name": "Add two numbers",
            "func": challenge_3,
            "args": [3, 5],
            "expected": 8
        },
        {
            "name": "Check if number is positive",
            "func": challenge_4,
            "args": [5],
            "expected": True
        },
        {
            "name": "Check if strings are equal",
            "func": challenge_5,
            "args": ["cat", "cat"],
            "expected": True
        },
        {
            "name": "Return length of list",
            "func": challenge_6,
            "args": [[1, 2, 3, 4, 5]],
            "expected": 5
        },
        {
            "name": "Return first item",
            "func": challenge_7,
            "args": [["apple", "banana", "cherry"]],
            "expected": "apple"
        },
        {
            "name": "Return last item",
            "func": challenge_8,
            "args": [["apple", "banana", "cherry"]],
            "expected": "cherry"
        },
        {
            "name": "Sum all numbers",
            "func": challenge_9,
            "args": [[1, 2, 3, 4, 5]],
            "expected": 15
        },
        {
            "name": "Count down",
            "func": challenge_10,
            "args": [5],
            "expected": [5, 4, 3, 2, 1]
        },
        {
            "name": "Find biggest number",
            "func": challenge_11,
            "args": [[3, 7, 2, 9, 1]],
            "expected": 9
        },
        {
            "name": "Find smallest number",
            "func": challenge_12,
            "args": [[3, 7, 2, 9, 1]],
            "expected": 1
        },
        {
            "name": "Sort a list",
            "func": challenge_13,
            "args": [[3, 1, 4, 1, 5]],
            "expected": [1, 1, 3, 4, 5]
        },
        {
            "name": "Reverse a list",
            "func": challenge_14,
            "args": [[1, 2, 3, 4, 5]],
            "expected": [5, 4, 3, 2, 1]
        },
        {
            "name": "Check if item is in list",
            "func": challenge_15,
            "args": [["apple", "banana"], "apple"],
            "expected": True
        },
        {
            "name": "Double each number",
            "func": challenge_16,
            "args": [[1, 2, 3]],
            "expected": [2, 4, 6]
        },
        {
            "name": "Count letter 'a'",
            "func": challenge_17,
            "args": ["banana"],
            "expected": 3
        },
        {
            "name": "FizzBuzz",
            "func": challenge_18,
            "args": [15],
            "expected": "FizzBuzz"
        },
        {
            "name": "Sum of even numbers",
            "func": challenge_19,
            "args": [[1, 2, 3, 4, 5, 6]],
            "expected": 12
        },
        {
            "name": "Remove duplicates",
            "func": challenge_20,
            "args": [[1, 2, 2, 3, 3, 3]],
            "expected": [1, 2, 3]
        }
    ]
    
    # Run tests
    passed = 0
    failed_tests = []
    
    print("\n" + "=" * 60)
    print("🎯 PYTHON LEARNING CHALLENGES - YOUR SCORE 🎯")
    print("=" * 60 + "\n")
    
    for i, test in enumerate(tests, 1):
        try:
            result = test["func"](*test["args"])
            
            if result == test["expected"]:
                print(f"✅ Challenge {i:2d}: {test['name']:<30} PASSED!")
                passed += 1
            else:
                print(f"❌ Challenge {i:2d}: {test['name']:<30} FAILED")
                failed_tests.append({
                    "num": i,
                    "name": test["name"],
                    "expected": test["expected"],
                    "got": result
                })
        except Exception as e:
            print(f"❌ Challenge {i:2d}: {test['name']:<30} ERROR: {str(e)[:30]}")
            failed_tests.append({
                "num": i,
                "name": test["name"],
                "expected": test["expected"],
                "got": f"ERROR: {str(e)[:30]}"
            })
    
    # Display score
    print("\n" + "=" * 60)
    score_percent = (passed / len(tests)) * 100
    
    if passed == len(tests):
        print(f"🎉 PERFECT SCORE! 🎉")
    elif passed >= 15:
        print(f"🌟 EXCELLENT! 🌟")
    elif passed >= 10:
        print(f"👍 GOOD JOB! 👍")
    else:
        print(f"💪 KEEP PRACTICING! 💪")
    
    print(f"\n📊 Score: {passed}/{len(tests)} ({score_percent:.0f}%)")
    print("=" * 60)
    
    # Show details for failed tests
    if failed_tests:
        print("\n🔍 DETAILS FOR FAILED CHALLENGES:")
        print("-" * 60)
        for fail in failed_tests:
            print(f"\nChallenge {fail['num']}: {fail['name']}")
            print(f"  Expected: {repr(fail['expected'])}")
            print(f"  Got:      {repr(fail['got'])}")
        print("\n" + "-" * 60)
        print("\n💡 TIP: Look at the comments in each challenge for hints!")
        print("   You can also ask for help or use Google to find answers.")
    
    print("\n" + "=" * 60)
    print("Run the file again after making changes to see your new score!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    run_tests()
