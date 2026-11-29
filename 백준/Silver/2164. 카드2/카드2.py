from collections import deque
queue = deque([num for num in range(1, int(input()) + 1)])

last = 0
while len(queue):
    last = queue.popleft()
    queue.rotate(-1)
    
print(last)