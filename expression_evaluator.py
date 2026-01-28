from typing import List
from fastapi import FastAPI, Query
from enum import Enum
from expression_eval import eval_exp

app = FastAPI(title="EXPRESSION EVALUATOR")

#Dict to map operators to single symbols for ease of use internally
special_op_to_symbol_map = {
    'sin':'@',
    'cos':'$',
    'tan':'&',
    'log':'~',
    'sqrt':';'
}

@app.post("/")
def expression_evaluator(expression):
    """
    This API computes the value of the given expression. The operands are integers and the operators can be \n
    1. Arithmetic => +, -, *, / \n
    2. sin, cos, tan, log, sqrt, !(factorial)
    3. Can also include paranthesis ( )\n
    Parameters: 
    
    \t expression = Math expression to be computed
    
    Returns:

    \t The result of operation
    """
    
    #The expression which is accepted as a string is to be stored in a list, where operators such as 
    #sin,cos etc need to be extracted and stored as a single list item
    special_op_list = ['sin','cos','tan','log','sqrt']
    for each in special_op_list:
        #Replacing the operator in the expression with a special internal character
        if each in expression:#If special operator is present
            expression=expression.replace(each,special_op_to_symbol_map[each])
    return eval_exp(expression)



    
    

   
