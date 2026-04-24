COMMON INPUT (Used in ALL Programs)

We will use same data:

requests = [98,183,37,122,14,124,65,67]
head = 53
1️⃣ FCFS Disk Scheduling
requests = [98,183,37,122,14,124,65,67]
head = 53

seek = 0

for r in requests:
    seek += abs(head - r)
    head = r

print("Total Seek Time =", seek)

👉 Order same as given.

2️⃣ SSTF (Shortest Seek Time First)
requests = [98,183,37,122,14,124,65,67]
head = 53
seek = 0

while requests:
    closest = min(requests, key=lambda x: abs(x-head))
    seek += abs(head-closest)
    head = closest
    requests.remove(closest)

print("Total Seek Time =", seek)

👉 Always nearest request.

3️⃣ SCAN (Elevator)
requests = [98,183,37,122,14,124,65,67]
head = 53
disk_size = 200

left = sorted([r for r in requests if r < head])
right = sorted([r for r in requests if r >= head])

seek = 0

for r in right:
    seek += abs(head-r)
    head=r

seek += abs(head-(disk_size-1))
head=disk_size-1

for r in reversed(left):
    seek += abs(head-r)
    head=r

print("Total Seek Time =", seek)

👉 Move one side → reverse.

4️⃣ C-SCAN
requests = [98,183,37,122,14,124,65,67]
head = 53
disk_size = 200

left = sorted([r for r in requests if r < head])
right = sorted([r for r in requests if r >= head])

seek=0

for r in right:
    seek+=abs(head-r)
    head=r

seek+=abs(head-(disk_size-1))
head=0

seek+=disk_size-1

for r in left:
    seek+=abs(head-r)
    head=r

print("Total Seek Time =", seek)

👉 Jump back instead of reversing.

5️⃣ LOOK Algorithm
requests = [98,183,37,122,14,124,65,67]
head = 53

left = sorted([r for r in requests if r < head])
right = sorted([r for r in requests if r >= head])

seek=0

for r in right:
    seek+=abs(head-r)
    head=r

for r in reversed(left):
    seek+=abs(head-r)
    head=r

print("Total Seek Time =", seek)

👉 Stops at last request (not disk end).

6️⃣ C-LOOK Algorithm
requests = [98,183,37,122,14,124,65,67]
head = 53

left = sorted([r for r in requests if r < head])
right = sorted([r for r in requests if r >= head])

seek=0

for r in right:
    seek+=abs(head-r)
    head=r

head=left[0]

for r in left:
    seek+=abs(head-r)
    head=r

print("Total Seek Time =", seek)