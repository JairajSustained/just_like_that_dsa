#* Stacks

stk = []
print(stk)

stk.append(4)
stk.append(3)


print(stk)

#* Pop from the stack.

x = stk.pop()

print(x)
print(stk)

print(stk[-1])

#* Ask if something is in the stack
if stk:
    print(True)

stk.pop()

# Queues - First in first out

from collections import deque

q = deque()

print(q)

#* Enqueue - Add element to the queue

q.append(5)
q.append(6)
print(q)


#* Dequeue (pop left) - Remove element from the left - O(1)
q.popleft()

#* Peak from the left - O(1)
q[0]

#* Peak from the right side - O(1)
q[-1]