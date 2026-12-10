#CyHelp Starter Code
breachYear = 2000

#Greets user
print("\nHello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you, " + userName)



#Recounts start of Cybersecurity

todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear

print("\nWow! That means it has been " + str(timePassed) + " years since the ILOVEYOU virus outbreak.")



#Introduces CIA Triad
print("Would you like to know more about the ILOVEYOU 2000 Malware Outbreak?")
giveInfo = input("Type 'yes' or 'no'\n").lower()

while giveInfo == 'yes':
    print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) none")
        
    topic = input().lower()
    
    if topic == "a":
        print("\nIn May 2000, the ILOVEYOU worm spread worldwide through emails with the subject line 'ILOVEYOU' and an attachment named 'LOVE-LETTER-FOR-YOU.TXT.vbs'. Once opened, it overwrote personal files like photos and documents, stole passwords, and automatically emailed itself to everyone in the victim's Microsoft Outlook address book, infecting tens of millions of Windows computers.\n")
    elif topic == "b":
        print("\nMajor organizations—including the Pentagon, the CIA, and the British Parliament—temporarily shut down their mail servers to contain the spread. Investigators traced the worm to creator Onel de Guzman in the Philippines, though he could not be prosecuted because the country did not yet have laws against malware at the time, which prompted the Philippines to pass the E-Commerce Act of 2000.\n")
    elif topic == "c":
        break
        
    else:
        print("\nSorry, I didn't catch that. Choose one of the option listed. \n")


#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n").lower()

#Shares my take
while giveInfo == 'yes':
    print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to CIA Triad, (b) my reaction, (c) my advice, or (d) none")
        
    topic = input().lower()
    
    if topic == "a":
        print("\nThis incident connects to Integrity and Availability because the worm overwrote and destroyed local files on infected computers and forced major organizations to shut down their email servers.\n")
    elif topic == "b":
        print("\nI agree with how organizations quickly shut down their mail servers to stop the worm from spreading further, though it showed how vulnerable systems were to social engineering attacks.\n")
    elif topic == "c":
        print("\nI would convince victims and everyday users to never open unexpected email attachments—even from people they know—and to double-check file extensions like .vbs.\n")
    elif topic == "d":
        break
        
    else:
        print("\nSorry, I didn't catch that. Choose one of the option listed. \n")


else:
    print("\nThanks for chatting with me, and I hope you learned something new!")