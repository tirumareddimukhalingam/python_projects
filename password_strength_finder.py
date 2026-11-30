print("<--------->PASSWORD STRENGTH ANALYZER<--------->")
import string
def password_strength(password):
    score =0
#check password length
    if len(password)>=8:
        score+=1
    if len(password)>=12:
            score+=2
#check lowercase letters
    if any(char.islower()for char in password):
        score+=1
#check uppercase letter
    if any(char.isupper()for char in password):
        score+=1
#check numbers
    if  any(char.isdigit()for char in password):
        score+=2
#check special characters    
    if any(char in string.punctuation for char in password):
       score+=3 
#display passwoord strength
    if score<=3:
         return "Weak"
    elif score<=5:
         return"Medium"
    elif score<=7:
         return"Strong"
    else:
         return"Very Strong"
password=input("Enter Your password:")
strength=password_strength(password)
print("password strength:",strength)