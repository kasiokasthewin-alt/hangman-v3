

import random
#word bank for hangman total game
words=["jazz", "microwave", "rhythm", "submarine", "onyx"]
one_word=random.choice(words)
print(one_word)
total_g=[]
Length=len(one_word)
print(Length)
point_system=0
print("You have 0 points")
guess_c=["_"]*Length
#Asks for a single letter
while True:
    if "_" in guess_c:
        print(" ".join (guess_c))

        character=input("What letter do you want to choose?:")
        if character in total_g:
#Shows that you've already used a specififc letter
            print("You have already tryed this letter")
        else:
                if character in one_word:
                    for i in range(len(one_word)):
                        if character==one_word[i]:
                            guess_c[i]=character
                            point_system+=1
                total_g.append(character)
        print(point_system)
#only when the full word was discovered
    else:
        print("You have found the word!!")
        break