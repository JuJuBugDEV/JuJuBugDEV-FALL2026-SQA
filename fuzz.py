import random
import string
import parser
import scanner
import graphtaint

def randomString():
    length = random.randint(0, 100)
    return ''.join(random.choice(string.printable) for _ in range(length))

def randomDictionary():
    dictionary = {}

    for i in range(random.randint(0, 20)):
        key = randomString()
        value = random.choice([
            randomString(),
            random.randint(-1000, 1000),
            True,
            False,
            None,
            []
        ])

        dictionary[key] = value

    return dictionary

def fuzzCheckIfWeirdYAML():
    errors = 0

    for i in range(100):
        test_input = randomString()

        try:
            parser.checkIfWeirdYAML(test_input)

        except Exception as e:
            errors += 1
            print(f"Input: {test_input!r}")
            print(f"Error: {e}")

    print("Function: checkIfWeirdYAML")
    print("Tests: 100")
    print(f"Errors: {errors}")

def fuzzStringFunction(function):
    errors = 0

    for i in range(100):
        test_input = randomString()

        try:
            function(test_input)

        except Exception as e:
            errors += 1
            print(f"Input: {test_input!r}")
            print(f"Error: {e}")

    print(f"Function: {function.__name__}")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzKeyMiner():
    errors = 0

    for i in range(100):
        dictionary = randomDictionary()
        value = randomString()

        try:
            parser.keyMiner(dictionary, value)

        except Exception as e:
            errors += 1
            print(f"Dictionary: {dictionary!r}")
            print(f"Value: {value!r}")
            print(f"Error: {e}")

    print("Function: keyMiner")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzGetKeyRecursively():
    errors = 0

    for i in range(100):
        dictionary = randomDictionary()
        keys = []

        try:
            parser.getKeyRecursively(dictionary, keys)

        except Exception as e:
            errors += 1
            print(f"Input: {dictionary!r}")
            print(f"Error: {e}")

    print("Function: getKeyRecursively")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzGetValuesRecursively():
    errors = 0

    for i in range(100):
        dictionary = randomDictionary()

        try:
            list(parser.getValuesRecursively(dictionary))

        except Exception as e:
            errors += 1
            print(f"Input: {dictionary!r}")
            print(f"Error: {e}")

    print("Function: getValuesRecursively")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzGetValsFromKey():
    errors = 0

    for i in range(100):
        dictionary = randomDictionary()
        target = randomString()
        values = []

        try:
            parser.getValsFromKey(dictionary, target, values)

        except Exception as e:
            errors += 1
            print(f"Dictionary: {dictionary!r}")
            print(f"Target: {target!r}")
            print(f"Error: {e}")

    print("Function: getValsFromKey")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzConstructHelmString():
    errors = 0

    for i in range(100):
        test_input = (
            randomString(),
            randomString(),
            randomString()
        )

        try:
            graphtaint.constructHelmString(test_input)

        except Exception as e:
            errors += 1
            print(f"Input: {test_input!r}")
            print(f"Error: {e}")

    print("Function: constructHelmString")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

def fuzzGetValidTaints():
    errors = 0

    for i in range(100):
        test_input = []

        for j in range(random.randint(0, 20)):
            test_input.append((
                randomString(),
                randomString()
            ))

        try:
            graphtaint.getValidTaints(test_input)

        except Exception as e:
            errors += 1
            print(f"Input: {test_input!r}")
            print(f"Error: {e}")

    print("Function: getValidTaints")
    print("Tests: 100")
    print(f"Errors: {errors}")
    print()

fuzzStringFunction(parser.checkIfWeirdYAML)
fuzzStringFunction(scanner.isValidUserName)
fuzzStringFunction(scanner.isValidPasswordName)
fuzzStringFunction(scanner.isValidKey)
fuzzGetKeyRecursively()
fuzzGetValuesRecursively()
fuzzGetValsFromKey()
fuzzKeyMiner()
fuzzConstructHelmString()
fuzzGetValidTaints()