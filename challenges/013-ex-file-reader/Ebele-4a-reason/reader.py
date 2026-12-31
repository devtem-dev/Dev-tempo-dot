#!/usr/bin/env python3
# Developer ¦ Ebele
# GitHub ¦ ebele-4a-reason
try: 
   with open("sample.txt", "r", encoding="utf-8") as file:
      number = 1
      for text in file:
        print(f"{number}.  {text.rstrip()}")
        number += 1
except FileNotFoundError:
  print("File not Found")
except OSError:
  print("File cannot be opened")