class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        n = len(asteroids)

        for i in range(n):
            if asteroids[i] > 0:
                stack.append(asteroids[i])

            else:   
                while stack and stack[-1] > 0 and stack[-1] < -asteroids[i]:
                    stack.pop()

                if not stack or stack[-1] < 0:
                    stack.append(asteroids[i])

                elif stack[-1] == -asteroids[i]:
                    stack.pop()
                
                else:
                    continue

        return stack
                    
        

        