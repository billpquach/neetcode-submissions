class Solution:
    def isValid(self, s: str) -> bool:
        # iterate through each char in s
        # one pair has to end before another closes it
        # ({}[])
        # ()
        # 
        # adding and removing from last index -> stack
        # add to stack as we iterate and pop and compare to previous
        # keep track of complement pairs

        complements = {"}": "{",
                        ")": "(",
                        "]": "["}
        stack = []

        # stack = "["
        # s[i] = ]
        for i in range(len(s)):

            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                stack.append(s[i])

            else:
                if len(stack) == 0:
                    return False
                curr_elem = stack.pop() # pop from empty list -> invalid
                if complements[s[i]] != curr_elem:
                    return False
        return len(stack) == 0


        