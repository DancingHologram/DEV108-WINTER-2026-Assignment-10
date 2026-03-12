#!/usr/bin/env python3

def get_words_from_file(filename):
    with open(filename) as file:
        text = file.read()    # read str from file

    # print(text)
    text = text.replace("\n", "")
    text = text.replace(",", "")
    text = text.replace(".", "")
    text = text.lower()
    
    words = text.split(" ")   # convert str to list
    words.sort()
    # print(words)
    return words

def get_unique_words(words):
    unique_words = []
    unique_words.append(words[0])
    
    for i in range(1, len(words)):
        if words[i] == words[i - 1]:
            continue
        else:
            unique_words.append(words[i])            
    return unique_words

def get_sentences_from_file(filename):
    with open(filename) as file:
        text = file.read()    # read str from file

    text = text.replace("\n", "")
    sentences = text.split(".")   # convert str to list
    return sentences

def get_number_of_lines_from_file(filename):
    with open(filename) as file:
        return sum(1 for line in file if line.strip())  # count non-empty lines

def main():
    filename = r"C:\Users\Corbin\Desktop\College Stuff\DEV108\DEV108 Python Stuff\python\exercises\ch10\gettysburg_address.txt"
    print("The Word Counter program\n")  

    # get words and unique words
    words = get_words_from_file(filename) # get list of words
    unique_words = get_unique_words(words)

    # display number of words and unique words   
    print("Number of words =", len(words))
    print("Number of unique words = ", len(unique_words))
 
    # get sentences
    sentences = get_sentences_from_file(filename)
    print("Number of sentences =", len(sentences))

    # get number of lines
    num_lines = get_number_of_lines_from_file(filename)
    print("Number of lines =", num_lines)

    # display unique words and their word counts
    print("Unique word occurrences:")
    for word in unique_words:
        print("    ", word, "=", words.count(word))

if __name__ == "__main__":
    main()
