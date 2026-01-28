import math
import re

#Function to return the output in scientific calculator notation
def format_result(val, eps=1e-12, sig_digits=10):
    # Treat very small values as zero
    if abs(val) < eps:
        return "0"

    # Round to significant digits
    rounded = round(val, sig_digits)

    # Convert to string
    s = f"{rounded:.{sig_digits}g}"#g - general format. Chooses fixed decimal or scientific notation automatically as required.

    # Scientific notation → calculator style
    if 'e' in s:
        base, exp = s.split('e')
        exp = int(exp)
        return f"{base}x10^{exp}"

    return s


'''
Algorithm for expression evaluation:
1. Convert expression to prefix
2. Use stack to evaluate the expression  
'''

# function to return precedence of operators
def precedence(c):
    if c in ['@','$','&','~',';','!']:
        return 4
    elif c == '^':
        return 3
    elif c in ('*', '/'):
        return 2
    elif c in ('+', '-'):
        return 1
    else:
        return -1

# function to check if operator is right-associative
def isRightAssociative(c):
    return c == '^'

# function to check if a character is an operator
def isOperator(c):
    return c in "+-*/^@$&~;!"

# function to convert infix expression to prefix
def infixToPrefix(s):
    st = []
    result = []

    i = len(s) - 1
    while i >= 0:
        c = s[i]

        # Multi-digit number
        if c.isdigit():
            num = []
            while i >= 0 and s[i].isdigit():
                num.append(s[i])
                i -= 1
            result.append(''.join(reversed(num)))
            continue  # important

        if c == ')':
            st.append(c)

        elif c == '(':
            while st and st[-1] != ')':
                result.append(st.pop())
            st.pop()  # remove ')'

        elif isOperator(c):
            while (st and isOperator(st[-1]) and
                  (precedence(st[-1]) > precedence(c) or
                   (precedence(st[-1]) == precedence(c) and isRightAssociative(c)))):
                result.append(st.pop())
            st.append(c)

        i -= 1

    while st:
        result.append(st.pop())

    return ' '.join(reversed(result))

#Expression evaluation
def eval_exp(exp):
    """
    The idea is to use a stack. In prefix notation, every operator comes before its operands 
    (e.g., +23). So while evaluating, we scan the expression from right to left. If we find an 
    operand, push it into the stack and if we find an operator, pop the top two elements, apply
    the operator, and push the result back.
    """
    arr = infixToPrefix(exp).split() #Converts the prefix string to a list of tokens which enable exp evaluation especially for multi digit numbers
    st=[]#Stack
    n = len(arr)

    # Traverse from right to left
    for i in range(n - 1, -1, -1):
        token = arr[i]
        
        # If it's an operand (number), push it onto the stack
        if token.lstrip().isdigit(): #Considers multidigit numbers
            st.append(int(token))

        # Otherwise, it must be an operator
        else:
            if token in ['+','-','*','/','^']:#Binary operators - pop 2 operands
                if len(st) < 2:#Checking stack size - validates the expression
                    raise ValueError("Invalid expression")
                val1 = st.pop()
                val2 = st.pop()
            else:#Unary operators - pop one operand
                if not st:
                    raise ValueError("Invalid expression")
                val1 = st.pop()              
            #Perform the operations
            if token == "+":
                st.append(val1 + val2)
            elif token == "-":
                st.append(val1 - val2)
            elif token == "*":
                st.append(val1 * val2)
            elif token == "/":
                if val2==0:
                    return "Divide by 0 error!!!"
                st.append(val1 / val2)
            elif token == "^":
                st.append(pow(val1, val2))
            elif token=="!":
                st.append(math.factorial(val1))
            elif token == ";":
                st.append(math.sqrt(val1))
            elif token=="~":
                st.append(math.log10(val1))
            elif token=="@":
                st.append(math.sin(math.radians(float(val1))))
            elif token == "$":
                st.append(math.cos(math.radians(float(val1))))
            elif token=="&":
                st.append(math.tan(math.radians(float(val1))))
            
    return float(format_result(st.pop()))

    