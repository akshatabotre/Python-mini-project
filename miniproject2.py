print("WELCOME TO THE QUIZ GAME")
quiz1 = input("Do you want to play the quiz game? (yes/no)\n")
if quiz1 == "yes":
    print("LETS START THE QUIZ :) ")
else:
    print("THANK YOU")
    exit()

total_score = 0

question_1 = input("Which planet is known as the “Red Planet”?\n Option A) venus\n Option B) jupiter\n Option C) mars\n Option D) earth\n ")
if question_1 == "mars":
    print('CORRECT!')
    total_score +=1
else:
    print('INCORRECT :( )')
   

question_2 = input("What has a face and two hands, but no arms or legs?”\n Option A) fan\n Option B) table\n Option C) chair\n Option D) clock\n ")
if question_2 == "clock":
    print('CORRECT!')
    total_score +=1
else:
    print('INCORRECT :( )')
    

question_3 = input("What comes once in a minute, twice in a moment, but never in a thousand years?”\n Option A) m\n Option B) t\n Option C) r\n Option D) c\n ")
if question_3 == "m":
    print('CORRECT!')
    total_score +=1
else:
    print('INCORRECT :( )')

    
question_4 = input("How many continents are there on Earth?”\n Option A) five\n Option B) four\n Option C) ten\n Option D) seven\n ")
if question_4 == "seven":
    print('CORRECT!')
    total_score +=1
else:
    print('INCORRECT :( )')
    

question_5 = input("What is the square root of 64?”\n Option A) 4\n Option B) 8\n Option C) 6\n Option D) 2\n ")
if question_5 == "8":
    print('CORRECT!')
    total_score +=1
else:
    print('INCORRECT :( )')
    exit()

print(f"YOUR TOTAL SCORE: {total_score}/5")

if total_score == 5:
    print("CONGRATULATION YOU SCORED FIRST PLACE")
else:
    print("TRY AGAIN")


