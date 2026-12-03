import json

# Defining Class Colours For Print Outputs
class bcolors:
    OKGREEN = '\033[92m'
    OKBLUE = '\033[94m'
    WARNING = '\033[93m'
    ENDC = '\033[0m'

# Defining Dictionary values of each element of the coin and the bag
Coin_Options = ("£2", "£1", "50p", "20p", "10p", "5p", "2p", "1p")
Coin_Weight = ("12.00", "8.75", "8.00", "5.00", "6.50", "3.25", "7.12", "3.56")
Bag_Weight = ("120.00", "175.00", "160.00", "250.00", "325.00", "32.5", "35.6", "356.00")
Bag_Value = ("20", "20", "10", "10", "5", "5", "1", "1")

# Starting Off Name Validation Handling
Name_Validation = False

# Checking name is valid letters, does not contain numbers and also length is longer  or equal to 3 which is the shortest name II While Loop
while Name_Validation == False:
    Volunteer_Name = input(bcolors.OKBLUE + "What is your name? " + bcolors.ENDC).replace(" ","")
    for char in Volunteer_Name:
        if (("A" <= char and char <= "Z" and Volunteer_Name.isdigit() == False and len(Volunteer_Name) >= 3) or ("a" <= char and char <= "z") and len(Volunteer_Name) >= 3):
            Name_Validation = True
            break
        elif (("A" <= char and char <= "Z" and Volunteer_Name.isdigit() == True and len(Volunteer_Name) >= 3) or ("a" <= char and char <= "z" and Volunteer_Name.isdigit() == False) and len(Volunteer_Name) >= 3):
            print(bcolors.WARNING + f"Please remove any numbers from your input" + bcolors.ENDC)
            break
        elif not (("A" <= char and char <= "Z" and Volunteer_Name.isdigit()) or ("a" <= char and char <= "z")):
            print(bcolors.WARNING + f"Please ensure your name contains letters." + bcolors.ENDC)
            break
        elif len(Volunteer_Name) < 3:
            print(bcolors.WARNING + f"Please ensure your name has a minimum of 3 characters." + bcolors.ENDC)
            break
        else:
            print("Name validation error.")

# Defining Volunteer Data Dictionary
Volunteer_Data = {
    "Volunteer_Name": f"{Volunteer_Name}",
    "Bags_Checked": 0,
    "Total_Value": 0,
    "Total_Accuracy": 0,
    }

# Reading The Json and Retrieving All The Dictionaries, Defining Data as all the dictionaries
with open("./Volunteer_Data.json", "r") as f:
    Data = json.load(f)

# If inputted name is in The json file, say welcome back and import the dictionary from json, if not make new dictionary in json with inputted name
if Volunteer_Name in Data:
    Volunteer_Data = Data[Volunteer_Name]
    print(f"Welcome back {Volunteer_Name}.")
elif Volunteer_Name not in Data:
    Data[Volunteer_Name] = Volunteer_Data
    print(f"Welcome new Volunteer, nice to meet you {Volunteer_Name}")

# Initial Write
with open("./Volunteer_Data.json", "w") as f:
    json.dump(Data, f, indent=4)

# Starting Off Coin Validation
Coin_Validated = False

# Checking Coin is a valid coin option from the Dictionary of coin types and then defining Coin Validation as True to start of Weight Calculation
while Coin_Validated == False and Name_Validation == True:
    Coin = input(bcolors.OKBLUE + "What coin type is the bag full of? Please add £ to the start of your input or p to the end if in pence. " + bcolors.ENDC).replace(" ","")
    if Coin in Coin_Options:
        Coin_Validated = True
        Weight_Calculation = False
    elif Coin not in Coin_Options:
        print(bcolors.WARNING + "You have not put a valid coin input in, please try again." + bcolors.ENDC)
    else: 
        print(bcolors.WARNING + "Stage 1: Coin Validation Error" + bcolors.ENDC)

# Entire check pulls the position of selected coin and then uses this position in the dictionary of required weight to figure out correct bag weight for coin type 
while Weight_Calculation == False and Coin_Validated == True:
    ListPosition = Coin_Options.index(Coin)
    Required_Weight = Bag_Weight[ListPosition]
    Required_Weight = int(float(Required_Weight))
    Weight_Calculation = True
    Weight_Validation = False

# Defining what Weight is and if Input and Weight Is valid.
Valid_Input = False
Valid_Weight = False
Weight = None

# Weight Validation, Checking weight by ensuring it is under required weight and if weight is dividied by coin type it is equal to 0 (Ensuring weight makes sense against coin type / can remove or add coins to rectify weight)
while Weight_Validation == False and Weight_Calculation == True:
    try:
        Weight = int(input(bcolors.OKBLUE + "What is the weight of the bag?" + bcolors.ENDC))
        Volunteer_Data["Bags_Checked"] = Volunteer_Data["Bags_Checked"] + 1
    except ValueError:
        print(bcolors.WARNING + "You must input a proper weight, please try again." + bcolors.ENDC)
        Weight_Validation = False
    if Weight == None:
        print(bcolors.WARNING + "Invalid Weight Input, please try again." + bcolors.ENDC)
        Weight_Validation = False
    elif Weight < 0:
        print(bcolors.WARNING + f"Total weight must be at least {Coin_Weight[ListPosition]} for a bag of {Coin_Options[ListPosition]} coins. You have inputted a negative, please try again." + bcolors.ENDC)
        Weight_Validation = False
    elif Weight % float(Coin_Weight[ListPosition]) == 0:
        Valid_Input = True
        if Valid_Input == True and Weight < Required_Weight:
            Add_Coins = Required_Weight - Weight
            Add_Coins = Add_Coins / float(Coin_Weight[ListPosition])
            Add_Coins = int(Add_Coins)
            print(bcolors.OKGREEN + f"You must add {Add_Coins} {Coin_Options[ListPosition]} coins to have a valid weight." + bcolors.ENDC)
            Weight_Validation = True
        elif Valid_Input == True and Weight > Required_Weight:
            Remove_Coins = Weight - Required_Weight
            Remove_Coins = Remove_Coins / float(Coin_Weight[ListPosition])
            Remove_Coins = int(Remove_Coins)
            print(bcolors.OKGREEN + f"You must remove {Remove_Coins} {Coin_Options[ListPosition]} coins to have a valid weight." + bcolors.ENDC)
            Weight_Validation = True
        elif Weight == Required_Weight:
            print(bcolors.OKGREEN + f"The bag is the correct weight, thanks {Volunteer_Name}" + bcolors.ENDC)
            Weight_Validation = True
            Valid_Weight = True
            Volunteer_Data["Total_Value"] = Volunteer_Data["Total_Value"] + int(Bag_Value[ListPosition])
    else:
        print(bcolors.WARNING + "Weight cannot be resolved by adding or removing coins, please check for foreign objects." + bcolors.ENDC)
else:
    (bcolors.WARNING + "Weight_Validation Error" + bcolors.ENDC)

# List of total bags checked and total value, option to see it.
# List of volunteers, bags counted and overall accuracy.
# Update final json data

# Write the Dictionaries back into the Json file including the new data from the volunteer
with open("./Volunteer_Data.json", "w") as f:
    json.dump(Data, f, indent=4)