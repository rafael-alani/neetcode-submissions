class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])

        res = 0
        operators = set(['+', '-', '*', '/'])
        tokens.reverse()
        operands_stack = []

        while tokens:
            token = tokens.pop()

            if token not in operators:
                operands_stack.append(int(token))
                continue
            
            b = operands_stack.pop()
            a = operands_stack.pop()
            match token:
                case '+':
                    res =  a + b
                case '-':
                    res = a - b
                case '*':
                    res = a * b
                case '/':
                    res = int(a / b)

            operands_stack.append(res)

        return res

        # while tokens:
        #     operands = deque()
        #     while tokens:
        #         token = tokens[0]
        #         if token not in operators:
        #             operands.append(int(tokens.popleft()))
        #         else:
        #             break
            
        #     operator = tokens.popleft()

        #     if len(operands) == 1:
        #         operands.appendleft(res)
            

        #     match operator:
        #         case '+':
        #             res = operands[0] + operands[1]
        #             break
        #         case '-':
        #             res = operands[0] - operands[1]
        #             break
        #         case '*':
        #             res = operands[0] * operands[1]
        #             break
        #         case '/':
        #             res = operands[0] // operands[1]
        #             break
        
        return res
                
            
            

            
            