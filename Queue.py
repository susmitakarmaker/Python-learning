# Enqueue (Insert) : (Enqueue মানে Data যোগ করা )

from collections import deque

books = deque()

books.append("Python")
books.append("Java")
books.append("C++")

print(books)

# Dequeue (Remove) : (Dequeue মানে Data Remove করা )

books.popleft()

print(books)

# Peek (Front Element দেখা) :

print(books[0])

# isEmpty (Queue খালি কিনা পরীক্ষা) :

if len(books) == 0:
    print("Queue is empty")
else:
    print("Queue is not empty")

