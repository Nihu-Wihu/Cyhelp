#CyHelp Starter Code
cybersecurityBirthYear = 1970

#Greets user
print("\nHello! I'm CyHelp.")
userName = input("What is your name?\n")
print("Nice to meet you, " + userName)



#Recounts start of Cybersecurity

todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - cybersecurityBirthYear

print("\nWow! That means it has been " + str(timePassed) + " years since Cybersecurity began!")
print("The field of Cybersecurity started in the 1970s when more and more information started being stored on computer systems and networks!")

input("Press enter to continue.\n") # ---> the \n makes the input line on the next line.


#Describes Cybersecurity

print("Cybersecurity refers to the practices that people use to protect computer systems and networks from digital threats and cyber attacks.")

print("These people can be government, nations, companies, community organizations and individuals.\n")



#Introduces CIA Triad
print("The CIA Triad is the model used to discuss cybersecurity. CIA stands for confidentiality, integrity and availability.")
print("Would you like to know more about the CIA Triad?")
giveInfo = input("Type 'yes' or 'no'\n").lower()

while giveInfo == 'yes':
    print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a)confidentiality, (b)integrity, (c)availability, or (d) none")
        
    topic = input().lower()
    
    if topic == "a":
        print("\nConfidentiality makes sure data is private.\n")
    elif topic == "b":
        print("\nIntegrity makes sure data has not been tampered with and can be trusted. \n")
    elif topic == "c":
        print("\nAvailability makes sure authorized people can access the data. \n")
    elif topic == "d":
        break
        
    else:
        print("\nSorry, I didn't catch that. Choose one of the option listed. \n")

else:
    print("\nThanks for chatting with me, and I hope you learned something new!")
