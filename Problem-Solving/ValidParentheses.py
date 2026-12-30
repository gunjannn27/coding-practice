def is_valid(expression):
    stack = []
    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack:
                return False
            if stack.pop() != brackets[char]:
                return False
    return len(stack) == 0
expression = "{[()]}"
if is_valid(expression):
    print("Valid Parentheses")
else:
    print("Invalid Parentheses")
