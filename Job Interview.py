import time as t

print("Welcome to your job interview! Answer 10 questions to get hired!")
while True:
    i = input("1. Are you new at jobs or have had experience?").lower()
    if i == "new":
        print("We need someone who has had experience. Not accepted.")
        break
    else:
        print("Okay.")
        i = int(input(" 2. How many years in shoplifting?: "))
        if i == 45:
            print("Hmm.")
            i = input("3. What are you best at?: ").lower()
            if i == "none" or i == "nothing":
                print("Being good at nothing? Perfect!")
                i = input("4. Have you ever made titanium out of wood? (yes/no): ").lower()
                if i == "yes":
                    print("Good.")
                    i = input("5. What's the square of 784238742387?: ")
                    if i == "6150,3040506,0743350457,769":
                        print("Oh ei.")
                        i = input("6. Have you ever thought in your life? (yes/no): ").lower()
                        if i == "no":
                            print("Exactly what we need!")
                            i = input("7. Do you know how to speak Kimoshi? (yes/no): ").lower()
                            if i == "yes":
                                print("You have to show me proof for that.")
                                i = input("8. Translate Hi I'm something to Kimoshi: ")
                                if i == "Qwer Ty uiop":
                                    print("Exactly!")
                                    i = input("9. Type ;ojmiwsed;oijzedou8re87yo87r9u8r98erw89ewr987re978erwuikjiuiozduidsy87DEAESRDTY&TRYE^UT&^TRYE%^&%&*^&*^&**^REFTGIFDSZDRTFYFRDXFRTYRFDS: ")
                                    if i == "Type ;oijzedou8re87yo87r9u8r98erw89ewr987re978erwuikjiuiozduidsy87DEAESRDTY&TRYE^UT&^TRYE%^&%&*^&*^&**^REFTGIFDSZDRTFYFRDXFRTYRFD":
                                        print("Good!")
                                        i = input("10. What does shoplifting mean?: ").lower()
                                        if i == "steal" or i == "stealing":
                                            print("You passed all the questions! You're hired!")
                                            t.sleep(2)
                                            print("Job: paint text")
                                            print("Salary: $2 a year")
                                            print("Benefits: free oxygen and drain water")
                                            print("Note: You pay us $1 every day.")
                                            break
                                        else:
                                            print("Bruh. Not accepted.")
                                            break
                                    else:
                                        print("You can't even type? Not accepted.")
                                        break
                                else:
                                    print("Why did you lie? Not accepted.")
                                    break
                            else:
                                print("Bro, it's so easy. Not accepted.")
                                break
                        else:
                            print("My guy, why do you think? Not accepted.")
                            break
                    else:
                        print("You can't even solve such a simple math sum? Not accepted.")
                        break
                else:
                    print("Ok, what. Not accepted.")
                    break
            else:
                print("Bro, why are you even good at that? Not accepted.")
                break
        elif i < 45:
            print("My guy, if you can't do such an easy thing, you're more useless than a sloth. GET OUT")
            break
        elif i > 45:
            print("Too much of experience. Not accepted.")
            break