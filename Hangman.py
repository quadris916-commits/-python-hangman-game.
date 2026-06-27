word="python"
display=["_","_","_","_","_","_"]
lives=5
count=[]
while lives > 0 and "_" in display:
    guess=input("enter the word")
    if guess in count:
        print("already guessed")
        continue
    count.append(guess)
    if guess in word.lower():
        print("correct")
        for i in range(len(word)):
            if word.lower()[i] == guess:
                display[i] = guess.upper()
        print("Word: " + " ".join(display))
    else:
        lives -= 1
        print(f"Wrong! {lives} lives left")

if "_" not in display:
    print("YOU WIN! The word was", word)
else:
    print("GAME OVER! The word was", word)