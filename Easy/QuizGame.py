print("Welcome to the Quiz!")
playing = input("Do you want to play? (yes/no): ")
if playing.lower() != "yes":
    print("Maybe next time!")
    quit()  
else:
    print("Great! Let's get started.")

score = 0
answers = input("What is the capital of France? ")
if answers.lower() == "paris":
    print("Correct!")
    score += 1  
else:
    print("Incorrect. The correct answer is Paris.")    

answers = input("What is 5 + 7? ")
if answers == "12":     
    print("Correct!")  
    score += 1
else:
    print("Incorrect. The correct answer is 12.")   

answers = input("What is the largest ocean on Earth? ")
if answers.lower() == "pacific":        
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is the Pacific Ocean.")    

answers = input("What is the chemical symbol for water? ")
if answers.lower() == "h2o":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is H2O.")

answers = input("Who wrote 'Romeo and Juliet'? ")
if answers.lower() == "william shakespeare":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is William Shakespeare.")  

answers = input("What is the largest planet in our solar system? ")
if answers.lower() == "jupiter":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is Jupiter.")  

print(f"You got {score} out of 6 questions correct.")
