answer= input("What is the answer to the Ultimate Question of Life, The Universe, and Everything? ")


answer = answer.strip().lower()

if answer == "42" or answer == "forty-two" or answer == "forty two":
    print("Correct! The answer to the Ultimate Question of Life, The Universe, and Everything is indeed 42.")
else:  print("Incorrect. The answer to the Ultimate Question of Life, The Universe, and Everything is 42.")