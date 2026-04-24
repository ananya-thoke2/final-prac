BASE STRUCTURE (COMMON FOR ALL 3)
pages = [7, 0, 1, 2, 0, 3, 0, 4]
frame_size = 3
frame = []
✅ 1️⃣ FIFO (First In First Out) — EASIEST
Idea:

👉 Remove oldest page

pages = [7, 0, 1, 2, 0, 3, 0, 4]
frame_size = 3
frame = []

for p in pages:
    if p not in frame:
        if len(frame) < frame_size:
            frame.append(p)
        else:
            frame.pop(0)   # ⭐ remove oldest
            frame.append(p)

print("FIFO Frames:", frame)

🧠 Memory:

FIRST IN → FIRST OUT
pop(0)
✅ 2️⃣ LRU (Least Recently Used)
Idea:

👉 Remove page not used for longest time

pages = [7, 0, 1, 2, 0, 3, 0, 4]
frame_size = 3
frame = []
recent = []

for p in pages:
    if p in frame:
        recent.remove(p)
        recent.append(p)
    else:
        if len(frame) < frame_size:
            frame.append(p)
        else:
            lru = recent.pop(0)   # ⭐ least recent
            frame.remove(lru)
            frame.append(p)
        recent.append(p)

print("LRU Frames:", frame)

🧠 Memory:

LEAST RECENT = remove oldest usage
✅ 3️⃣ MFU (Most Frequently Used) — ONLY SMALL CHANGE ⭐
Idea:

👉 Remove page used MOST times

pages = [7, 0, 1, 2, 0, 3, 0, 4]
frame_size = 3
frame = []
freq = {}

for p in pages:
    freq[p] = freq.get(p, 0) + 1

    if p not in frame:
        if len(frame) < frame_size:
            frame.append(p)
        else:
            mfu = max(frame, key=lambda x: freq[x])  # ⭐ most frequent
            frame.remove(mfu)
            frame.append(p)

print("MFU Frames:", frame)

