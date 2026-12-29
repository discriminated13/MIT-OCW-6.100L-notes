# Problem Set 2, hangman.py
# Name:	Debanjan Biswas
# Collaborators: Self
# Time spent:

import random
import string

# -----------------------------------
# HELPER CODE
# -----------------------------------

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    returns: list, a list of valid words. Words are strings of lowercase letters.

    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)

    returns: a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------
# END OF HELPER CODE
# -----------------------------------


# Load the list of words to be accessed from anywhere in the program
wordlist = load_words()

def has_player_won(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: boolean, True if all the letters of secret_word are in letters_guessed,
        False otherwise
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"sea
    yes = 0

    if secret_word == "":
        return True
    else :
        for i in range(len(secret_word)) :
            for j in range(len(letters_guessed)) :
                if secret_word[i] == letters_guessed[j] :
                    yes = yes + 1

        return yes == len(secret_word)

def get_word_progress(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters and asterisks (*) that represents
        which letters in secret_word have not been guessed so far
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    s = ""
    sflag = False

    if secret_word == "" :
        s = ""
    else :
        for i in range(len(secret_word)) :
            for j in range(len(letters_guessed)) :
                if secret_word[i] == letters_guessed[j] :
                    sflag = True
                    if sflag :
                        s = s + secret_word[i]
                    break
                else :
                    sflag = False
            if not sflag :
                s = s + "*"

    return s


def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters that represents which
      letters have not yet been guessed. The letters should be returned in
      alphabetical order
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    s = string.ascii_lowercase
    flag = False
    new = ""
    if letters_guessed == [] :
        return s
    else :
        for i in range(len(s)) :
            for j in range(len(letters_guessed)) :
                if s[i] != letters_guessed[j] :
                    flag = True
                else :
                    flag = False
                    break

            if flag :
                new = new + s[i]

    return new

def hangman(secret_word, with_help, letters_guessed):
    """
    secret_word: string, the secret word to guess.
    with_help: boolean, this enables help functionality if true.

    Starts up an interactive game of Hangman.

    * At the start of the game, let the user know how many
      letters the secret_word contains and how many guesses they start with.

    * The user should start with 10 guesses.

    * Before each round, you should display to the user how many guesses
      they have left and the letters that the user has not yet guessed.

    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a single letter (or help character '!'
      for with_help functionality)

    * If the user inputs an incorrect consonant, then the user loses ONE guess,
      while if the user inputs an incorrect vowel (a, e, i, o, u),
      then the user loses TWO guesses.

    * The user should receive feedback immediately after each guess
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the
      partially guessed word so far.

    -----------------------------------
    with_help functionality
    -----------------------------------
    * If the guess is the symbol !, you should reveal to the user one of the
      letters missing from the word at the cost of 3 guesses. If the user does
      not have 3 guesses remaining, print a warning message. Otherwise, add
      this letter to their guessed word and continue playing normally.

    Follows the other limitations detailed in the problem write-up.
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    letters_of_word = len(secret_word)
    num_guesses = 10
    s = ""
    while num_guesses > 0 :
        if get_word_progress(secret_word, s) != secret_word :
            print("I am thinking of a word that is", letters_of_word,"letters long")
            print("You have",num_guesses,"left")

            print("Available letters for you:",get_available_letters(s))
            guess = input("Please guess a letter")
        
            if guess in secret_word :
                s = s + guess
                print("---------------------------------------------------")
                print("Good guess:",get_word_progress(secret_word, s))
                print("---------------------------------------------------")
                num_guesses = 10
            else :
                s = s +  guess
                print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
                print("Sorry but",get_word_progress(secret_word, s))
                print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
                num_guesses = num_guesses - 1
           # print(s)
        else :
            num_guesses = 0

# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the lines to test

if __name__ == "__main__":
    # To test your game, uncomment the following three lines.

     secret_word = choose_word(wordlist)
     letters_guessed = []
     print(has_player_won(secret_word, letters_guessed))
     with_help = False
     hangman(secret_word, with_help, letters_guessed)

    # After you complete with_help functionality, change with_help to True
    # and try entering "!" as a guess!

    ###############

    # SUBMISSION INSTRUCTIONS
    # -----------------------
    # It doesn't matter if the lines above are commented in or not
    # when you submit your pset. However, please run ps2_student_tester.py
    # one more time before submitting to make sure all the tests pass.
    
