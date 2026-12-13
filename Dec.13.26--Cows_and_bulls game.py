  import random 

   def  generate_secret():
     digit = list(range(10))
     random. shuffle(digit)
     return''.join([str(digit) for digit in digit [:4]])


   def calcaulate_cows_and_bulls(secret,guess):
      bulls= sum([1 for i in range (4) if guess[i]==secret[i]])
      cows= sum([1 for i in range (4) if guess [i]in secret])-bulls

     return cows, bulls

  def main():
    secret = generate_secret()
    print('I have generated a 4- digit number with unique digit.Try to guess it!')

   While true:
     guess = input ('Guess:')
     if len(guess)==4 and guess.isdigit() and len(set(guess))==4:
     cows,bulls = calculate_cow_and_bulls(secrte,guess)
    print(f'{cows} cows,{bulls} bulls')

    if bulls==4:
      print('congratulation! You guessed the correct number')
      break
    else:
     print ("invalid guess. please enter a 4-digit number with unique digit.')

 if_name_=='_main__':
  main()
