import json
with open("Volunteer_Data.json", "r") as file:
    Data = json.load(file)

class bcolors:
    OKGREEN = '\033[92m'
    OKBLUE = '\033[94m'
    WARNING = '\033[93m'
    ENDC = '\033[0m'

Coin_Options = ("£2", "£1", "50p", "20p", "10p", "5p", "2p", "1p")
Coin_Weight = ("12.00", "8.75", "8.00", "5.00", "6.50", "3.25", "7.12", "3.56")
Bag_Weight = ("120.00", "175.00", "160.00", "250.00", "325.00", "32.5", "35.6", "356.00")
Bag_Value = ("20", "20", "10", "10", "5", "5", "1", "1")

Name_Validation = False

while Name_Validation == False:
    Volunteer_Name = input(bcolors.OKBLUE + "What is your name? " + bcolors.ENDC).replace(" ","")
    for char in Volunteer_Name:
        if (("A" <= char and char <= "Z" and Volunteer_Name.isdigit() == False and len(Volunteer_Name) >= 3) or ("a" <= char and char <= "z") and len(Volunteer_Name) >= 3):
            Name_Validation = True
            print(bcolors.OKGREEN + f"Welcome {Volunteer_Name}" + bcolors.ENDC)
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

Volunteer_Data = {
    "Volunteer_Name": f"{Volunteer_Name}",
    "Bags_Checked": "0",
    "Total_Value": "",
    "Total_Accuracy": "",
    }


with open("./Volunteer_Data.json", "r") as f:
    Data = json.load(f)

if Volunteer_Name in Data:
    Volunteer_Data = Data[Volunteer_Name]
    print(f"Welcome back {Volunteer_Name}.")
elif Volunteer_Name not in Data:
    with open("Volunteer_Data.json", "a") as f:
        json.dump(Volunteer_Data, f, indent = 4)
        f.write(', \n')
    print(f"Welcome new Volunteer, nice to meet you {Volunteer_Name}")

# Read JSON Data, Fill In Volunteer Data
# Testing JSON capabilities before making logic to find or create volunteer data.

Coin_Validated = False

while Coin_Validated == False and Name_Validation == True:
    Coin = input(bcolors.OKBLUE + "What coin type is the bag full of? Please add £ to the start of your input or p to the end if in pence. " + bcolors.ENDC).replace(" ","")
    if Coin in Coin_Options:
        Coin_Validated = True
        Weight_Calculation = False
    elif Coin not in Coin_Options:
        print(bcolors.WARNING + "You have not put a valid coin input in, please try again." + bcolors.ENDC)
    else: 
        print(bcolors.WARNING + "Stage 1: Coin Validation Error" + bcolors.ENDC)

while Weight_Calculation == False and Coin_Validated == True:
    ListPosition = Coin_Options.index(Coin)
    Required_Weight = Bag_Weight[ListPosition]
    Required_Weight = int(float(Required_Weight))
    Weight_Calculation = True
    Weight_Validation = False

Valid_Input = False
Valid_Weight = False

Weight = None

while Weight_Validation == False and Weight_Calculation == True:
    try:
        Weight = int(input(bcolors.OKBLUE + "What is the weight of the bag?" + bcolors.ENDC))
        Volunteer_Data["Bags_Checked"] = Volunteer_Data["Bags_Checked"] + "1"
        Volunteer_Data["Total_Value"] = Volunteer_Data["Total_Value"] + Bag_Value[ListPosition]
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
    else:
        print(bcolors.WARNING + "Weight cannot be resolved by adding or removing coins, please check for foreign objects." + bcolors.ENDC)
else:
    (bcolors.WARNING + "Weight_Validation Error" + bcolors.ENDC)

# List of total bags checked and total value, option to see it.
# List of volunteers, bags counted and overall accuracy.
# Update final json data