alpha_list=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def encrypt_word(word_input,shift):
        word_input_list = list(word_input)
        print(word_input_list)
        cipher_text = ""
        for i,ch in enumerate(word_input):
                index = alpha_list.index(ch)
                new_index = (index + shift) % 26
                cipher_text += alpha_list[new_index]

        print(cipher_text)
        #print("".join(word_input_list))

def decrypt_word(word_input,shift):
        word_input_list = list(word_input)
        print(word_input_list)
        original_text = ""
        for i,ch in enumerate(word_input):
                index = alpha_list.index(ch)
                new_index = (index - shift) % 26
                original_text += alpha_list[new_index]

        print(original_text)

action_input =input("Enter what to do encrypt or decrypt ?")
word_input = input("Enter the word ").lower()
shift = int(input("Enter the shift for the input"))
if action_input=='encrypt':
        encrypt_word(word_input,shift)
else:
        decrypt_word(word_input,shift)




 



        
 
 
    
