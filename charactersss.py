char = input("Enter any character, if you input a number, then numbers should be up until 10: ")
if char in ("1","2","3","4","5","6","7","8","9","10"):
    print("your character is a number")
elif char in ("a","b","c","d","e","f","g","h","i","j","k","l","m",
"n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I""J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"):
    print("your character is a letter")
else:
    print("Your character is a special character")