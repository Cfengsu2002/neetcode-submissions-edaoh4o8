class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # follow sequence
        stack=[] 
        # tokens=["1","2","+","3","*","4","-"]
        # stack = 9 4
        for token in tokens:
            if (token[0]=='-' and token[1:].isdigit()) or token.isdigit():
                stack.append(int(token))
            elif token=='+':
                stack.append(stack.pop()+stack.pop())
            elif token=='-':
                stack.append(-(stack.pop()-stack.pop()))
            elif token=='*':
                stack.append(stack.pop()*stack.pop())
            elif token=='/':
                right = stack.pop()
                left = stack.pop()

                result = abs(left) // abs(right)

                if left * right < 0:
                    result = -result

                stack.append(result)
        return stack[0]
            
            
        