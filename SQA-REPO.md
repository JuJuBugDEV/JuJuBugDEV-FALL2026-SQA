Team Name: JuJuBugDEV
Team Member: Julia Vallely
Semester: Fall 2026

FUZZING
fuzz.py generates random inputs and tests 10 python methods. For this project I kept the picked methods the same throughout all sections

checkIfWeirdYAML      |   parser.py
keyMiner              |   parser.py
getKeyRecursively     |   parser.py
getValuesRecursively  |   parser.py
getValsFromKey        |   parser.py
isValidUserName       |   parser.py
isValidPasswordName   |   parser.py
isValidKey            |   scanner.py
constructHelmString   |   graphtaint.py
getValidTaints        |   graphtaint.py

Pythons random and string libraries generates dictionaries, strings, tuples, and lists. 

FORENSICS
Again, I used the same methods and before. 

Python's logging library makes foresnics.py and logging was added to the methods in scanner.py, parser.py, and graphtaint.py. They tracked timestamps, events, input data types, and functrion names.

CONTINUOUS INTEGRATION
.githup/workflows/python.build.yml file

I had to to change the workflow slightly to make sure the dependencies could install and call fuzz.py to execute automatically when I push my changes. 

It failed at first because testKeyCount was looking for 226 keys, found 208 instead. 22 tests passed and 1 failed.

I learned how these inputs can test python methods and how forensic logging can help me understand execution.