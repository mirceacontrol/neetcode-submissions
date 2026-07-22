class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = "([{}])"
        for c in s:
            if c == "(" or c == "[" or c == "{":
                stack.append(c)
            else:
                if not stack:
                    return False
                else:
                    if c == ")":
                        if stack[-1] == "(":
                            stack.pop()
                        else:
                            return False
                    elif c == "]":
                        if stack[-1] == "[":
                            stack.pop()
                        else:
                            return False
                    elif c == "}":
                        if stack[-1] == "{":
                            stack.pop()
                        else:
                            return False
            print(stack)
        if not stack:
            return True
        else:
            return False