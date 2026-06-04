alpha_list=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def casercipher(original_text, shift, encode_or_decode):
    if encode_or_decode=='D':
        shift *=-1
    cipher=""
    for i in original_text:
        if i in alpha_list:
            index=alpha_list.index(i)
            shift_location=index+shift
            cipher+=alpha_list[shift_location]

    print(f"The {encode_or_decode}d word is {cipher}")
should_Continue=True
while should_Continue:
    direction=input("Type E for Encode and D for Decode ")
    original_text=input("Enter the word ").lower()
    shift=int(input("Enter the shift "))  
    casercipher(original_text,shift,direction)
    
    choice=input("Type 'yes' to contine and 'no' to Stop ")
    if choice=='no':
        should_Continue=False
        print("GoodBye !! ")
         

