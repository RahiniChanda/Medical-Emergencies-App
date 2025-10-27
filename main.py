def beginning():
    # intro paragraph
    print("Preparing for Medical Emergencies App")
    print("")
    print("We understand that you are currently facing or preparing for a medical emergency.")
    print("")
    print("Please type one of the numbers corresponsing to the situation for resources regarding the emergency. The resources will tell you what to do for the emergency or provide you the warning signs. ")
    print("")
    print("If you or someone else is currently dealing with one of these severe conditions, CALL 911 IMMEDIATELY and use the resources until the paramedics arrive.")
    print("")
    
    # list of emergencies
    print("Number --> Emergency")
    emergencies = {
        1: "Difficulty Breathing",
        2: "Choking",
        3: "Heart Attack",
        4: "Stroke",
        5: "Allergic Reaction",
        6: "Diabetic Emergency",
        7: "Severe Bleeding"
    }
    for i in range(1, 8):
        print(f"• ({i}) --> {emergencies[i]}")
    print("")

beginning()
print("")
    
while True:
    while True:
        user_input = input("ENTER NUMBER 1-7 (0 to end session): ")
        print("")
        if user_input.isdigit():
            user_input = int(user_input)
            if 0 <= user_input <= 7:
                break
            else:
                print("Please enter a number between 0 and 7.")
        else:
            print("Please enter a valid number.")
    
    if user_input == 0:
        break
    
    if user_input == 1: # difficulty breathing
        print("* IMMEDIATELY CALL 911 OR THE CPR HELPLINE IF YOU OR SOMEONE ELSE IS HAVING DIFFICULTY BREATHING RIGHT NOW.")
        print("")
        print("(1) DIFFICULTY BREATHING RESOURCES:")
        print("• CPR video: https://www.youtube.com/watch?v=6eRwgM2Pa4o")
        print("• CPR article: https://www.redcross.org/take-a-class/cpr/performing-cpr/cpr-steps ")
        print("• CPR helpline: 1-877-AHA-4CPR.")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 2: # choking
        print("* IMMEDIATELY CALL 911 IF YOU OR SOMEONE ELSE IS CHOKING RIGHT NOW.")
        print("")
        print("(2) CHOKING RESOURCES:")
        print("• Heimlich Manuver video: https://www.youtube.com/watch?v=ZVYOEMP5sKo")
        print("• Heimlich Manuver article: https://www.massgeneralbrigham.org/en/about/newsroom/articles/heimlich-maneuver#:~:text=Make%20a%20fist%20with%20one,Repeat%20up%20to%205%20times.")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 3: # heart attack
        print("* IMMEDIATELY CALL 911 IF YOU OR SOMEONE ELSE IS SUSPECTING/HAVING A HEART ATTACK RIGHT NOW.")
        print("")
        print("(3) HEART ATTACK RESOURCES:")
        print("• Heart Attack Warning Signs video: https://www.youtube.com/watch?v=jouwrfr7_S0 ")
        print("• Heart Attack Warning Signs article: https://www.massgeneralbrigham.org/en/about/newsroom/articles/warning-signs-of-heart-attack  ")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 4: # stroke
        print("* IMMEDIATELY CALL 911 IF YOU OR SOMEONE ELSE IS SUSPECTING/HAVING A STROKE RIGHT NOW.")
        print("")
        print("(4) STROKE RESOURCES:")
        print("• Stroke Warning Signs video: https://www.youtube.com/watch?v=knyTSTwGBxA")
        print("• Stroke Warning Signs article: https://www.cdc.gov/stroke/signs_symptoms.htm#:~:text=Call%209%2D1%2D1%20immediately,headache%20with%20no%20known%20cause.")
        print("• Stroke helpline: 1-888-4-STROKE (1-888-478-7653)")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 5: # allergic reaction
        print("* IMMEDIATELY CALL 911 IF YOU OR SOMEONE ELSE IS HAVING A SEVERE ALLERGIC REACTION RIGHT NOW.")
        print("")
        print("(5) ALLERGIC REACTION RESOURCES:")
        print("• Epipen video: https://www.youtube.com/watch?v=zT5knrcfKug")
        print("• Epipen article: https://www.med.unc.edu/pediatrics/cccp/wp-content/uploads/sites/1156/gravity_forms/1-188e5632d99d8f770a150fd48b72fb22/2021/02/How_to_Use_EpiPen_Autoinjector.pdf")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 6: # diabetic emergency
        print("(6) DIABETIC EMERGENCY RESOURCES:")
        print("")
        print("• Diabetic Emergency video: https://www.youtube.com/watch?v=L06DNMRcy98")
        print("• Diabetic Emergency article: https://www.redcross.org.uk/first-aid/learn-first-aid/diabetic-emergency ")
        print("• Diabetic Emergency helpline: 1-800-121-2096")
        print("• All emergencies: call 911")
        print("")
        continue
        
    elif user_input == 7: # severe bleeding
        print("* IMMEDIATELY CALL 911 IF YOU OR SOMEONE ELSE IS SEVERELY BLEEDING RIGHT NOW.")
        print("")
        print("(7) SEVERE BLEEDING RESOURCES:")
        print("• Severe Bleeding video: https://www.youtube.com/watch?v=jYtJS1PtNq0")
        print("• Severe Bleeding article: https://www.redcross.org/take-a-class/resources/learn-first-aid/bleeding-life-threatening-external#:~:text=Apply%20direct%20pressure.,if%20no%20tourniquet%20is%20available.")
        print("• All emergencies: call 911")
        print("")
        continue
        
while True:
    user_rating = float(input("We hope we were able to help you. How do you rate our services out of 5 stars? (ex. 4.34): "))
    
    if 0 <= user_rating <= 3.5:
        print("Your rating is approximately " + str(round(user_rating)) + " stars.")
        print("We are sorry that your experience was not the best. We will send you an anonymous survey where you can provide feedback.")
        break
    elif 3.5 <= user_rating <= 5:
        print("Your rating is approximately " + str(round(user_rating)) + " stars.")
        print("We are glad that you had a good experience.")
        break
    else:
        print("This is not a valid rating. You can only provide a number between 0 and 5 stars.")
