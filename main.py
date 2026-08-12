import random
import sys

DATABASE = {
    "1": {
        "name": "🏀 NBA",
        "players": [
            "LeBron James", "Steph Curry", "Giannis Antetokounmpo", "Nikola Jokic", "Luka Doncic",
            "Kevin Durant", "Joel Embiid", "Jayson Tatum", "Devin Booker", "Anthony Davis",
            "Jimmy Butler", "Kawhi Leonard", "Kyrie Irving", "Damian Lillard", "Paul George",
            "Ja Morant", "Trae Young", "Donovan Mitchell", "Anthony Edwards", "Shai Gilgeous-Alexander",
            "Bam Adebayo", "De'Aaron Fox", "Pascal Siakam", "Jaylen Brown", "Zion Williamson",
            "Tyrese Haliburton", "Domantas Sabonis", "Rudy Gobert", "Karl-Anthony Towns", "Bradley Beal",
            "Klay Thompson", "Draymond Green", "Chris Paul", "Russell Westbrook", "James Harden",
            "DeMar DeRozan", "Zach LaVine", "Jrue Holiday", "Mikal Bridges", "OG Anunoby",
            "Lauri Markkanen", "Jalen Brunson", "Chet Holmgren", "Victor Wembanyama", "Paolo Banchero",
            "Brandon Ingram", "CJ McCollum", "Jarrett Allen", "Evan Mobley", "Darius Garland",
            "Tyler Herro", "Jordan Poole", "Anfernee Simons", "Bojan Bogdanovic", "Buddy Hield",
            "Myles Turner", "John Collins", "Nikola Vucevic", "Deandre Ayton", "Clint Capela",
            "Michael Porter Jr.", "Aaron Gordon", "Khris Middleton", "Fred VanVleet", "Norman Powell",
            "Bennedict Mathurin", "Jalen Green", "Alperen Sengun", "Jabari Smith Jr.", "Keyonte George",
            "Scoot Henderson", "Brandon Miller", "Ausar Thompson", "Amen Thompson", "Dereck Lively II",
            "Josh Giddey", "Lu Dort", "Alex Caruso", "Derrick White", "Marcus Smart",
            "Malcolm Brogdon", "Immanuel Quickley", "RJ Barrett", "Scottie Barnes", "Desmond Bane",
            "Jaren Jackson Jr.", "Steven Adams", "Brook Lopez", "Bobby Portis", "Grayson Allen"
        ]
    },
    "2": {
        "name": "🏆 EuroLeague",
        "players": [
            "Kostas Sloukas", "Mathias Lessort", "Kendrick Nunn", "Nikola Mirotic", "Shane Larkin",
            "Mike James", "Wade Baldwin", "Mario Hezonja", "Walter Tavares", "Facundo Campazzo",
            "Nigel Hayes-Davis", "Kostas Papanikolaou", "Thomas Walkup", "Sasha Vezenkov", "Ioannis Papapetrou",
            "Dinos Mitoglou", "Nigel Williams-Goss", "Shaquielle McKissic", "Alec Peters", "Jan Vesely",
            "Tomas Satoransky", "Will Clyburn", "Tornike Shengelia", "Kevin Punter", "Lorenzo Brown",
            "Scottie Wilbekin", "Marko Guduric", "Nick Calathes", "Georgios Papagiannis", "Johannes Voigtmann",
            "Nikola Milutinov", "Shavon Shields", "Devin Booker", "Jordan Loyd", "Naz Mitrou-Long",
            "Luca Vildoza", "Dante Exum", "Yam Madar", "Alpha Diallo", "Jaron Blossomgame",
            "Donta Hall", "Keenan Evans", "Rolands Smits", "Sylvain Francisco", "Tadas Sedekerskis",
            "Markus Howard", "Ch Moneke", "Nikos Rogkavopoulos", "Tyler Dorsey", "Giannoulis Larentzakis",
            "Michalis Lountzis", "Leandro Bolmaro", "Jabari Parker", "Billy Hernangomez", "Juancho Hernangomez",
            "Sertac Sanli", "Yago dos Santos", "Bruno Caboclo", "Rokas Jokubaitis", "Oscar da Silva",
            "Nadir Hifi", "TJ Shorts", "Bonzie Colson", "Isaia Cordinier", "Thanasis Antetokounmpo",
            "Vassilis Spanoulis", "Dimitris Diamantidis", "Theodoros Papaloukas", "Antonis Fotsis", "Nikos Galis",
            "Giorgos Printezis", "Kostas Tsartsaris", "Nikos Zisis", "Stratos Perperoglou", "Kostas Kaimakoglou",
            "Sofoklis Schortsianitis", "Vangelis Mantzaris", "Dimitris Agravanis", "Lefteris Bochoridis", "Panagiotis Kalaitzakis"
        ]
    },
    "3": {
        "name": "⚽ Ποδόσφαιρο (Μπάλα)",
        "players": [
            "Lionel Messi", "Cristiano Ronaldo", "Kylian Mbappé", "Erling Haaland", "Jude Bellingham",
            "Kevin De Bruyne", "Vinícius Júnior", "Harry Kane", "Mohamed Salah", "Rodri",
            "Bukayo Saka", "Phil Foden", "Antoine Griezmann", "Lautaro Martínez", "Virgil van Dijk",
            "Alisson Becker", "Thibaut Courtois", "Marc-André ter Stegen", "Ederson", "Manuel Neuer",
            "William Saliba", "Ruben Dias", "Antonio Rüdiger", "John Stones", "Kyle Walker",
            "Achraf Hakimi", "Theo Hernandez", "Federico Dimarco", "Alejandro Grimaldo", "Trent Alexander-Arnold",
            "Declan Rice", "Martin Ødegaard", "Federico Valverde", "Toni Kroos", "Luka Modrić",
            "Bernardo Silva", "Bruno Fernandes", "Florian Wirtz", "Jamal Musiala", "Pedri",
            "Gavi", "Frenkie de Jong", "Alexis Mac Allister", "Enzo Fernández", "Moises Caicedo",
            "Son Heung-min", "Rafael Leão", "Victor Osimhen", "Khvicha Kvaratskhelia", "Rodrygo",
            "Gabriel Martinelli", "Cole Palmer", "Ollie Watkins", "Alexander Isak", "Darwin Núñez",
            "Julian Alvarez", "Marcus Rashford", "Jack Grealish", "Christopher Nkunku", "Dušan Vlahović",
            "Romelu Lukaku", "Karim Benzema", "N'Golo Kanté", "Sadio Mané", "Riyad Mahrez",
            "Neymar Jr.", "Luis Suárez", "Robert Lewandowski", "Thomas Müller", "Joshua Kimmich",
            "Leon Goretzka", "Serge Gnabry", "Kingsley Coman", "Leroy Sané", "Manuel Akanji",
            "Josko Gvardiol", "Eduardo Camavinga", "Aurélien Tchouaméni", "Brahim Díaz", "Arda Güler",
            "Endrick", "Lamine Yamal", "Pau Cubarsí", "Xavi Simons", "Loïs Openda"
        ]
    }
}

def main():
    print("🏀 ΚΑΛΩΣ ΗΡΘΑΤΕ ΣΤΟ ULTIMATE AUCTION DRAFT! 🏀")
    print("-" * 50)
    
    # 1. Ονόματα φίλων
    names_input = input("Γράψτε τα ονόματα των παικτών χωρισμένα με κόμμα (π.χ. Νίκος, Κώστας): ")
    friends = [f.strip() for f in names_input.split(',')]
    
    if len(friends) < 2:
        print("❌ Πρέπει να είστε τουλάχιστον 2 παίκτες!")
        return

    # 2. Επιλογή Κατηγορίας
    print("\nΕπιλέξτε Κατηγορία:")
    for key, cat in DATABASE.items():
        print(f"[{key}] {cat['name']}")
        
    choice = input("Δώστε τον αριθμό κατηγορίας (1, 2 ή 3): ").strip()
    if choice not in DATABASE:
        print("❌ Μη έγκυρη επιλογή.")
        return
        
    selected_category = DATABASE[choice]
    print(f"\n✅ Επιλέξατε: {selected_category['name']}")
    
    # 3. Προετοιμασία pool παικτών (5 παίκτες ανά άτομο για τη δημοπρασία)
    players_pool = selected_category['players'].copy()
    random.shuffle(players_pool)
    
    pool_size = len(friends) * 5
    auction_pool = players_pool[:pool_size]
    
    # 4. Αρχικοποίηση πορτοφολιών και ρόστερ
    INITIAL_BUDGET = 20
    wallets = {f: INITIAL_BUDGET for f in friends}
    rosters = {f: [] for f in friends}
    
    print(f"\n🔥 ΞΕΚΙΝΑΕΙ Η ΔΗΜΟΠΡΑΣΙΑ! Ο καθένας έχει διαθέσιμο μπάτζετ: {INITIAL_BUDGET}€")
    print(f"Στόχος: Να κλείσετε πεντάδα (5 παίκτες ο καθένας).")
    print("-" * 50)
    
    # 5. Κύριος κύκλος δημοπρασίας για κάθε παίκτη από το pool
    while auction_pool and any(len(rosters[f]) < 5 for f in friends):
        print(f"\n📋 ΔΙΑΘΕΣΙΜΟI ΠΑΙΚΤΕΣ ΠΡΟΣ ΔΗΜΟΠΡΑΣΙΑ:")
        for idx, p in enumerate(auction_pool, 1):
            print(f"  {idx}. {p}")
            
        print("\n--- ΤΡΕΧΟΥΣΑ ΚΑΤΑΣΤΑΣΗ ΠΟΡΤΟΦΟΛΙΩΝ ---")
        for f in friends:
            print(f"👤 {f} -> Μπάτζετ: {wallets[f]}€ | Ομάδα: {[item[0] for item in rosters[f]]}")
            
        sel = input("\n[HOST] Διάλεξε τον αριθμό του παίκτη που βγαίνει σε δημοπρασία (ή γράψε 'exit' για έξοδο): ").strip()
        
        if sel.lower() == 'exit':
            break
            
        try:
            sel_idx = int(sel) - 1
            if sel_idx < 0 or sel_idx >= len(auction_pool):
                print("❌ Λάθος αριθμός παίκτη. Ξαναδοκίμασε.")
                continue
        except ValueError:
            print("❌ Βάλε έγκυρο αριθμό.")
            continue
            
        target_player = auction_pool.pop(sel_idx)
        
        print(f"\n🚨 ΔΗΜΟΠΡΑΣΙΑ ΓΙΑ ΤΟΝ: **{target_player.upper()}** (Αρχική τιμή: 0€)")
        
        current_highest_bidder = None
        current_bid = 0
        
        # Ζωντανό Bidding
        while True:
            bidder = input("Ποιος χτυπάει; (Γράψτε όνομα φίλου ή 'pass' αν τελείωσαν τα χτυπήματα): ").strip()
            
            if bidder.lower() == 'pass':
                break
                
            if bidder not in friends:
                print("❌ Ο παίκτης δεν υπάρχει στην παρέα.")
                continue
                
            try:
                amount = int(input(f"Πόσα δίνει συνολικά ο/η {bidder} (πρέπει > {current_bid}): "))
            except ValueError:
                print("❌ Βάλε έγκυρο αριθμό.")
                continue
                
            if amount <= current_bid:
                print(f"❌ Η προσφορά πρέπει να είναι μεγαλύτερη από {current_bid}€!")
                continue
                
            if wallets[bidder] < amount:
                print(f"❌ Ο/Η {bidder} δεν έχει τόσα λεφτά! Έχει μόνο {wallets[bidder]}€.")
                continue
                
            current_highest_bidder = bidder
            current_bid = amount
            print(f"✅ Νέα κορυφαία προσφορά: {bidder} με {amount}€!")
            
        # Κατοχύρωση παίκτη
        if current_highest_bidder:
            wallets[current_highest_bidder] -= current_bid
            rosters[current_highest_bidder].append((target_player, current_bid))
            print(f"\n🎉 ΟΠΑΠΑ! Ο {target_player} πήγε στον/στην **{current_highest_bidder}** για **{current_bid}€**!")
        else:
            print(f"\n💤 Κανείς δεν χτύπησε τον {target_player}, έμεινε ελεύθερος.")

    print("\n🏁 Η ΔΗΜΟΠΡΑΣΙΑ ΟΛΟΚΛΗΡΩΘΗΚΕ!")
    for f in friends:
        print(f"\n{f} (Υπόλοιπο: {wallets[f]}€):")
        for p, cost in rosters[f]:
            print(f" - {p} ({cost}€)")

if __name__ == "__main__":
    main()