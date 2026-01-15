# Lys van items beskikbaar in die winkel
Items = ["Kaas","Melk","Brood"]

# Lys van pryse wat ooreenstem met die items
Prys = [50,30,15]

# Lee lys om die items wat die gebruiker kies te stoor (Trollie)
Trollie = []

# Vra die gebruiker of hulle items wil koop (sentinel)
Vraag = input("Wil jy graag n Item koop J/N? ")

# Hoof lys wat loop terwyl die gebruiker 'J' kies
while Vraag == "J":
    # Vra watter item die gebruiker wil koop
    Keuse = input(f"Wat wil jy graag koop {Items}: ")

    # Voeg die item by die Trollie en wys die prys
    if Keuse == "Kaas":
        Trollie.append("Kaas")  # Voeg Kaas by Trollie
        print(f"Dit sal jou R50 kos ")
    elif Keuse == "Melk":
        Trollie.append("Melk")  # Voeg Melk by Trollie
        print(f"Dit sal jou R30 kos ")
    elif Keuse == "Brood":
        Trollie.append("Brood")  # Voeg Brood by Trollie
        print(f"Dit sal jou R15 kos ")
    else:
        # As die item nie beskikbaar is nie
        print("Jou begeurte item is nie beskikbaar nie")

    # Vra die gebruiker of hulle 'n item wil verwyder
    Remove = input("Wil jy n item verwyder? J/N? ")
    if Remove == "J":
        # Vra watter item om te verwyder
        Verwyder = input(f"Watter item wil jy verwyder? {Trollie} ")
        if Verwyder in Trollie:
            Trollie.remove(Verwyder)  # Verwyder item uit Trollie
            print(f"{Verwyder} is verwyder van jou trollie")
        else:
            # As die item nie in Trollie is nie
            print("Item nie in trollie nie... probeer weer")

    # Stop die lys as die gebruiker 3 items in die Trollie het
    if len(Trollie) >= 3:
        print("Jy het 3 items gekoop, trollie is vol, POS stop.")
        break

    # Vra die gebruiker of hulle nog items wil koop (sentinel update)
    Vraag = input("Wil jy nog n item koop J/N? ")

# Begin kwitansie / finale uitset
Totaal = 0
print("\nJou items in trollie:")

# Loop deur elke items in die Trollie om dit te vertoon en totaal te bereken
for item in Trollie:
    if item == "Kaas":
        print("Kaas R50")
        Totaal += 50
    elif item == "Melk":
        print("Melk R30")
        Totaal += 30
    elif item == "Brood":
        print("Brood R15")
        Totaal += 15

# Wys die finale totaal van alle items
print(f"Totaal: R{Totaal}")
print("Dankie vir jou tyd :)")