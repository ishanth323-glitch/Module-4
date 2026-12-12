# File Handling in Python: Count Lines Not Starting with 'T'
import os

file_path = "story.txt" if os.path.exists("story.txt") else os.path.join(os.path.dirname(__file__), "story.txt")

count = 0
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        if line and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
