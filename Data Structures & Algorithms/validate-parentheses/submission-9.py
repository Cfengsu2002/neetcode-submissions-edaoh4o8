class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]#
        for i in range(len(s)): #
            if(stack and s[i]==')' and stack[-1]!='('): #
                return False
            elif(stack and s[i]==']' and stack[-1]!='['): #
                return False
            elif(stack and s[i]=='}' and stack[-1]!='{'): #
                return False
            elif(stack and s[i]==')' and stack[-1]=='('): #
                stack.pop()
            elif(stack and s[i]==']' and stack[-1]=='['): #
                stack.pop()
            elif(stack and s[i]=='}' and stack[-1]=='{'): #
                stack.pop()
            else:
                stack.append(s[i])
        return True if not stack else False


        # time complexity: O(n)
        #space complexity: O(n)