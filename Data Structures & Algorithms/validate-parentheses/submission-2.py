class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        for i in s:
            print(stk)
            if i == '[' or i == '(' or i == '{':
                stk.append(i)
            else:
                if len(stk) == 0:
                    return False
                last = stk.pop()
                if (last == '[' and i == ']') or (last == '{' and i == '}') or (last == '(' and i == ')') :
                    continue
                else:
                    return False
        
        return len(stk) == 0
