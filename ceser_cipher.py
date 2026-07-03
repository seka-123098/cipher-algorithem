
def plain_text_to_ciper_text(plain_text,key):
    if key >=1 and key <= 25 :
        temp =""
        alph = ['A', 'B', 'C','D','E','F', 'G', 'H','I',
                        'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
                        'R', 'S', 'T', 'U','V', 'W', 'X', 'Y', 'Z']
        for i in plain_text.upper():
                if i not in alph:# this line deals with the empty space in a sentence
                    continue
                index = alph.index(i)# this step take the letter form the user entred input and get the corresponding
                                        #index in list of alphabate and store it in index veriable
                key_value=index+key# then as in ceseor cipher key is added to the index and stored it in key_value
                    
                if key_value >= 26:#this step check the key_value if it is > than 26 if it is then it is %26
                        key_value = key_value%26

                ciper = alph[key_value]#in this step we are inputing the key_value in alph and stor it in ciper
                temp = temp + ciper#since it is running in a loop we need to store the value in a variable 
        return temp     #and we return the ciper text
    else:
          return "enter a valid key"
        

def ciper_to_plain_text(ciper):
    alph = ['A', 'B', 'C','D','E','F', 'G', 'H','I',
                'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
                'R', 'S', 'T', 'U','V', 'W', 'X', 'Y', 'Z']
    for key in range(1,26):
        text = ""
        for i in ciper.upper():
            
            if i not in alph:
                continue
                
            c_index = alph.index(i)# this step take the letter form the ciper and get the corresponding
                                        #index in list of alphabate and store it in c_index veriable
            org_index = (c_index - key)# then as in ceseor cipher key is subtracted from the index and stored it in org_index

            if org_index < 0:#this step check the key_value if it is < than 0 if it is then 26 is added
                    org_index = org_index + 26
                
            plain_text = alph[org_index]#in this step we are inputing the org_index in alph and stor it in plain_text
            text = text + plain_text #since it is running in a loop we need to store the value in a variable 
        print(f"key = {key}  \nplain text = {text}")
       


    
        
     
     
        

        
            


             

       