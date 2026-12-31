# 013-ex-file-reader
- A Python-based program that reads files and also handles errors in cases where the file is not found or can't be opened.
---
## What it Does
- This program reads a file (any file, but for this I used a .txt file). The program opens the file `with open() as file:`, reads it, and then displays the content.
- It also handles cases where the file can't be found, `except FileNotFoundError:`, and Python displays the message *File not Found*.
- It also handles cases where the file can't be opened, `except OSError:`, and Python displays *File cannot be opened*.
---
### File structure
- Challenges/
-  README.md
-  sample.txt
-  reader.py
---
*Challenge 013 by Ebele*

*GitHub: [ebele-4a-reason](https://github.com/ebele-4a-reason)*
