import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
wordlist=["aardvark","baboon","camel"]


chosen_word= random.choice(wordlist)
print(chosen_word)
length_chosen_word = len(chosen_word)
ch=""
for i in range(0,length_chosen_word):
    ch+="_"
print(ch)
ch_list=list(ch)
given_word=list(chosen_word)
lives=6
game_over = False
while not game_over:
    ch1=""
    flag=0
    guess=input("Guess a letter ")
    for i in range(0,length_chosen_word):
        if guess==given_word[i]:
            flag+=1
            ch_list[i]=guess
            ch1+=ch_list[i]
        else:
            ch1+=ch_list[i]
    
    print(ch1)
    if flag==0:
        lives-=1
        print(stages[lives])
        if lives== 0:
          game_over = True
          print("You lose !!")
    else:
      print(stages[lives])
  
  
    if "_" not in ch1:
      game_over= True
      print("You win !!")
    


