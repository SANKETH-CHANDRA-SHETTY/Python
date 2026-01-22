import random
from words import wordsList

selectedWord=(random.choice(list(wordsList)))
maxAttempts=2*len(selectedWord)

selectedWordCharCount={}
correctSelection=0
selectedCharIdx=[]
for i in range(len(selectedWord)):
    try:
       selectedWordCharCount[selectedWord[i].lower()][0] += 1
       selectedWordCharCount[selectedWord[i].lower()].append(i)
    except KeyError:
       selectedWordCharCount[selectedWord[i].lower()] = [1, i]

print(f"{wordsList[selectedWord]}")
while maxAttempts>0:
    curChar=(input("Input a single character: ")[0]).lower()
    try:
       if selectedWordCharCount[curChar][0] > 0:
           print("Input Character is present in the word")
           selectedWordCharCount[curChar][0] -= 1
           selectedCharIdx.append(selectedWordCharCount[curChar.lower()][1])
           for x in range(len(selectedWord)):
               if x in selectedCharIdx:
                   print(f"{selectedWord[x]}",end=" ")
               else:
                   print(f"_",end=" ")
           selectedWordCharCount[curChar.lower()].pop(1)
           correctSelection+=1
           if correctSelection==len(selectedWord):
               print(f"Word: {selectedWord}")
               print("Congrats! Word Correctly guessed")
               break

       else:
           print("You have Selected all instances of Input Character present in the word")
    except KeyError:
       print("No instance of the Input Character")

    maxAttempts-=1

if maxAttempts<=0:
    print(f"Word: {selectedWord}")
    print(f"Max Attempts Completed ! Better Luck next time ")