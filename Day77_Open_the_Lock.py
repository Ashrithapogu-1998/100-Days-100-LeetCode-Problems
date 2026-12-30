from collections import deque

class Solution:
    def openLock(self, deadends, target):
        dead = set(deadends)

        if "0000" in dead:
            return -1

        queue = deque([("0000", 0)])
        visited = set(["0000"])

        while queue:
            current, moves = queue.popleft()

            if current == target:
                return moves

            for i in range(4):
                digit = int(current[i])

                for change in [-1, 1]:
                    new_digit = (digit + change) % 10

                    new_state = (
                        current[:i] +
                        str(new_digit) +
                        current[i+1:]
                    )

                    if new_state not in dead and new_state not in visited:
                        visited.add(new_state)
                        queue.append((new_state, moves + 1))

        return -1
        
