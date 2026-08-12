<<<<<<< HEAD
import os
import random
import sqlite3
import streamlit as st

DB_FILE = "draft_game_v5.db"

def init_db():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS game_state (key TEXT PRIMARY KEY, value TEXT)")
    conn.commit()
    conn.close()

def get_db(key, default=None):
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("SELECT value FROM game_state WHERE key = ?", (key,))
    row = c.fetchone()
    conn.close()
    return eval(row[0]) if row else default

def set_db(key, value):
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO game_state (key, value) VALUES (?, ?)", (key, repr(value)))
    conn.commit()
    conn.close()

init_db()
DATABASE = {
    "NBA": [
        # PG (40)
        {"name": "Steph Curry", "pos": "PG"}, {"name": "Luka Doncic", "pos": "PG"}, {"name": "Shai Gilgeous-Alexander", "pos": "PG"}, {"name": "Trae Young", "pos": "PG"}, {"name": "Ja Morant", "pos": "PG"},
        {"name": "Tyrese Haliburton", "pos": "PG"}, {"name": "De'Aaron Fox", "pos": "PG"}, {"name": "Jalen Brunson", "pos": "PG"}, {"name": "Damian Lillard", "pos": "PG"}, {"name": "Kyrie Irving", "pos": "PG"},
        {"name": "Darius Garland", "pos": "PG"}, {"name": "Cade Cunningham", "pos": "PG"}, {"name": "LaMelo Ball", "pos": "PG"}, {"name": "Scoot Henderson", "pos": "PG"}, {"name": "Fred VanVleet", "pos": "PG"},
        {"name": "Chris Paul", "pos": "PG"}, {"name": "Russell Westbrook", "pos": "PG"}, {"name": "Jrue Holiday", "pos": "PG"}, {"name": "Derrick White", "pos": "PG"}, {"name": "Mike Conley", "pos": "PG"},
        {"name": "Tyus Jones", "pos": "PG"}, {"name": "Cole Anthony", "pos": "PG"}, {"name": "Markelle Fultz", "pos": "PG"}, {"name": "Keyonte George", "pos": "PG"}, {"name": "Amen Thompson", "pos": "PG"},
        {"name": "Marcus Smart", "pos": "PG"}, {"name": "Malcolm Brogdon", "pos": "PG"}, {"name": "Immanuel Quickley", "pos": "PG"}, {"name": "Josh Giddey", "pos": "PG"}, {"name": "Lu Dort", "pos": "PG"},
        {"name": "Alex Caruso", "pos": "PG"}, {"name": "Tre Jones", "pos": "PG"}, {"name": "Dennis Schroder", "pos": "PG"}, {"name": "Pat Beverley", "pos": "PG"}, {"name": "Gabe Vincent", "pos": "PG"},
        {"name": "Jevon Carter", "pos": "PG"}, {"name": "Delon Wright", "pos": "PG"}, {"name": "Payton Pritchard", "pos": "PG"}, {"name": "Jose Alvarado", "pos": "PG"}, {"name": "Vasilije Micic", "pos": "PG"},
        # SG (40)
        {"name": "Devin Booker", "pos": "SG"}, {"name": "Donovan Mitchell", "pos": "SG"}, {"name": "Anthony Edwards", "pos": "SG"}, {"name": "Jaylen Brown", "pos": "SG"}, {"name": "Zach LaVine", "pos": "SG"},
        {"name": "Bradley Beal", "pos": "SG"}, {"name": "Tyler Herro", "pos": "SG"}, {"name": "Anfernee Simons", "pos": "SG"}, {"name": "Jordan Poole", "pos": "SG"}, {"name": "Austin Reaves", "pos": "SG"},
        {"name": "Desmond Bane", "pos": "SG"}, {"name": "Malik Monk", "pos": "SG"}, {"name": "Klay Thompson", "pos": "SG"}, {"name": "Gary Trent Jr.", "pos": "SG"}, {"name": "Buddy Hield", "pos": "SG"},
        {"name": "Caris LeVert", "pos": "SG"}, {"name": "Norman Powell", "pos": "SG"}, {"name": "Bennedict Mathurin", "pos": "SG"}, {"name": "Shaedon Sharpe", "pos": "SG"}, {"name": "Brandin Podziemski", "pos": "SG"},
        {"name": "Grayson Allen", "pos": "SG"}, {"name": "Bogdan Bogdanovic", "pos": "SG"}, {"name": "Donte DiVincenzo", "pos": "SG"}, {"name": "Lonnie Walker IV", "pos": "SG"}, {"name": "Cam Thomas", "pos": "SG"},
        {"name": "AJ Griffin", "pos": "SG"}, {"name": "Max Strus", "pos": "SG"}, {"name": "Sam Hauser", "pos": "SG"}, {"name": "Pat Connaughton", "pos": "SG"}, {"name": "Josh Hart", "pos": "SG"},
        {"name": "Alec Burks", "pos": "SG"}, {"name": "Chris Duarte", "pos": "SG"}, {"name": "Terance Mann", "pos": "SG"}, {"name": "Jaden Ivey", "pos": "SG"}, {"name": "Ben Mathurin", "pos": "SG"},
        {"name": "Moses Moody", "pos": "SG"}, {"name": "Malik Beasley", "pos": "SG"}, {"name": "Seth Curry", "pos": "SG"}, {"name": "Damion Lee", "pos": "SG"}, {"name": "Shake Milton", "pos": "SG"},
        # SF (40)
        {"name": "LeBron James", "pos": "SF"}, {"name": "Kevin Durant", "pos": "SF"}, {"name": "Jayson Tatum", "pos": "SF"}, {"name": "Jimmy Butler", "pos": "SF"}, {"name": "Kawhi Leonard", "pos": "SF"},
        {"name": "Paul George", "pos": "SF"}, {"name": "Mikal Bridges", "pos": "SF"}, {"name": "OG Anunoby", "pos": "SF"}, {"name": "Brandon Ingram", "pos": "SF"}, {"name": "DeMar DeRozan", "pos": "SF"},
        {"name": "Michael Porter Jr.", "pos": "SF"}, {"name": "Franz Wagner", "pos": "SF"}, {"name": "Scottie Barnes", "pos": "SF"}, {"name": "Harrison Barnes", "pos": "SF"}, {"name": "Andrew Wiggins", "pos": "SF"},
        {"name": "Trey Murphy III", "pos": "SF"}, {"name": "Gordon Hayward", "pos": "SF"}, {"name": "Dillon Brooks", "pos": "SF"}, {"name": "Herb Jones", "pos": "SF"}, {"name": "Jalen Williams", "pos": "SF"},
        {"name": "De'Andre Hunter", "pos": "SF"}, {"name": "Saddiq Bey", "pos": "SF"}, {"name": "Caleb Martin", "pos": "SF"}, {"name": "Jae Crowder", "pos": "SF"}, {"name": "Rui Hachimura", "pos": "SF"},
        {"name": "Taurean Prince", "pos": "SF"}, {"name": "Naji Marshall", "pos": "SF"}, {"name": "Duncan Robinson", "pos": "SF"}, {"name": "Haywood Highsmith", "pos": "SF"}, {"name": "Kenrich Williams", "pos": "SF"},
        {"name": "Julian Champagnie", "pos": "SF"}, {"name": "Otto Porter Jr.", "pos": "SF"}, {"name": "Cedi Osman", "pos": "SF"}, {"name": "TJ Warren", "pos": "SF"}, {"name": "Keon Johnson", "pos": "SF"},
        {"name": "Peyton Watson", "pos": "SF"}, {"name": "Julian Phillips", "pos": "SF"}, {"name": "Jarace Walker", "pos": "SF"}, {"name": "Toumani Camara", "pos": "SF"}, {"name": "Ausar Thompson", "pos": "SF"},
        # PF (40)
        {"name": "Giannis Antetokounmpo", "pos": "PF"}, {"name": "Anthony Davis", "pos": "PF"}, {"name": "Zion Williamson", "pos": "PF"}, {"name": "Paolo Banchero", "pos": "PF"}, {"name": "Lauri Markkanen", "pos": "PF"},
        {"name": "Pascal Siakam", "pos": "PF"}, {"name": "Julius Randle", "pos": "PF"}, {"name": "Karl-Anthony Towns", "pos": "PF"}, {"name": "Draymond Green", "pos": "PF"}, {"name": "Aaron Gordon", "pos": "PF"},
        {"name": "Khris Middleton", "pos": "PF"}, {"name": "John Collins", "pos": "PF"}, {"name": "Bobby Portis", "pos": "PF"}, {"name": "PJ Washington", "pos": "PF"}, {"name": "Jabari Smith Jr.", "pos": "PF"},
        {"name": "Keegan Murray", "pos": "PF"}, {"name": "Jerami Grant", "pos": "PF"}, {"name": "Kyle Kuzma", "pos": "PF"}, {"name": "Jonathan Kuminga", "pos": "PF"}, {"name": "Dorian Finney-Smith", "pos": "PF"},
        {"name": "Grant Williams", "pos": "PF"}, {"name": "Naz Reid", "pos": "PF"}, {"name": "Jalen Smith", "pos": "PF"}, {"name": "Obi Toppin", "pos": "PF"}, {"name": "Taylor Hendricks", "pos": "PF"},
        {"name": "Davis Bertans", "pos": "PF"}, {"name": "Maxi Kleber", "pos": "PF"}, {"name": "Kelly Olynyk", "pos": "PF"}, {"name": "Santi Aldama", "pos": "PF"}, {"name": "Dean Wade", "pos": "PF"},
        {"name": "Xavier Tillman", "pos": "PF"}, {"name": "Trendon Watford", "pos": "PF"}, {"name": "Noah Clowney", "pos": "PF"}, {"name": "Kenneth Lofton Jr.", "pos": "PF"}, {"name": "Gui Santos", "pos": "PF"},
        {"name": "Garrison Mathews", "pos": "PF"}, {"name": "Anthony Black", "pos": "PF"}, {"name": "Bilal Coulibaly", "pos": "PF"}, {"name": "Jarace Walker", "pos": "PF"}, {"name": "Saben Lee", "pos": "PF"},
        # C (40)
        {"name": "Nikola Jokic", "pos": "C"}, {"name": "Joel Embiid", "pos": "C"}, {"name": "Victor Wembanyama", "pos": "C"}, {"name": "Domantas Sabonis", "pos": "C"}, {"name": "Bam Adebayo", "pos": "C"},
        {"name": "Rudy Gobert", "pos": "C"}, {"name": "Chet Holmgren", "pos": "C"}, {"name": "Myles Turner", "pos": "C"}, {"name": "Jarrett Allen", "pos": "C"}, {"name": "Evan Mobley", "pos": "C"},
        {"name": "Nikola Vucevic", "pos": "C"}, {"name": "Deandre Ayton", "pos": "C"}, {"name": "Clint Capela", "pos": "C"}, {"name": "Brook Lopez", "pos": "C"}, {"name": "Alperen Sengun", "pos": "C"},
        {"name": "Jusuf Nurkic", "pos": "C"}, {"name": "Steven Adams", "pos": "C"}, {"name": "Walker Kessler", "pos": "C"}, {"name": "Mark Williams", "pos": "C"}, {"name": "Daniel Gafford", "pos": "C"},
        {"name": "Dereck Lively II", "pos": "C"}, {"name": "Trayce Jackson-Davis", "pos": "C"}, {"name": "Nick Richards", "pos": "C"}, {"name": "Day'Ron Sharpe", "pos": "C"}, {"name": "Andre Drummond", "pos": "C"},
        {"name": "Mason Plumlee", "pos": "C"}, {"name": "Dwight Powell", "pos": "C"}, {"name": "Bismack Biyombo", "pos": "C"}, {"name": "Alex Len", "pos": "C"}, {"name": "Goga Bitadze", "pos": "C"},
        {"name": "Jeremiah Robinson-Earl", "pos": "C"}, {"name": "Mo Bamba", "pos": "C"}, {"name": "Zach Collins", "pos": "C"}, {"name": "Christian Wood", "pos": "C"}, {"name": "Dario Saric", "pos": "C"},
        {"name": "Luka Garza", "pos": "C"}, {"name": "Tristan Thompson", "pos": "C"}, {"name": "Robin Lopez", "pos": "C"}, {"name": "Boban Marjanovic", "pos": "C"}, {"name": "DeAndre Jordan", "pos": "C"}
    ],
    "EuroLeague": [
        # PG (40)
        {"name": "Kostas Sloukas", "pos": "PG"}, {"name": "Mike James", "pos": "PG"}, {"name": "Shane Larkin", "pos": "PG"}, {"name": "Facundo Campazzo", "pos": "PG"}, {"name": "Thomas Walkup", "pos": "PG"},
        {"name": "Lorenzo Brown", "pos": "PG"}, {"name": "Nick Calathes", "pos": "PG"}, {"name": "Nigel Williams-Goss", "pos": "PG"}, {"name": "Luca Vildoza", "pos": "PG"}, {"name": "Keenan Evans", "pos": "PG"},
        {"name": "TJ Shorts", "pos": "PG"}, {"name": "Sylvain Francisco", "pos": "PG"}, {"name": "Yam Madar", "pos": "PG"}, {"name": "Rokas Jokubaitis", "pos": "PG"}, {"name": "Yago dos Santos", "pos": "PG"},
        {"name": "Markus Howard", "pos": "PG"}, {"name": "Carsen Edwards", "pos": "PG"}, {"name": "Nadir Hifi", "pos": "PG"}, {"name": "Vassilis Spanoulis", "pos": "PG"}, {"name": "Dimitris Diamantidis", "pos": "PG"},
        {"name": "Theodoros Papaloukas", "pos": "PG"}, {"name": "Nikos Zisis", "pos": "PG"}, {"name": "Vangelis Mantzaris", "pos": "PG"}, {"name": "Lefteris Bochoridis", "pos": "PG"}, {"name": "Dimitris Moraitis", "pos": "PG"},
        {"name": "Vassilis Xanthopoulos", "pos": "PG"}, {"name": "Vassilis Mouratos", "pos": "PG"}, {"name": "Neoklis Avdalas", "pos": "PG"}, {"name": "Paris Lee", "pos": "PG"}, {"name": "Nate Wolters", "pos": "PG"},
        {"name": "Pierria Henry", "pos": "PG"}, {"name": "Chris Jones", "pos": "PG"}, {"name": "Milos Teodosic", "pos": "PG"}, {"name": "Neno Dimitrijevic", "pos": "PG"}, {"name": "Devon Hall", "pos": "PG"},
        {"name": "Maodo Lo", "pos": "PG"}, {"name": "Kamil Sipahi", "pos": "PG"}, {"name": "Kanter Ozdemiroglu", "pos": "PG"}, {"name": "Thomas Heurtel", "pos": "PG"}, {"name": "Leo Westermann", "pos": "PG"},
        # SG (40)
        {"name": "Kendrick Nunn", "pos": "SG"}, {"name": "Wade Baldwin", "pos": "SG"}, {"name": "Tyler Dorsey", "pos": "SG"}, {"name": "Scottie Wilbekin", "pos": "SG"}, {"name": "Marko Guduric", "pos": "SG"},
        {"name": "Jordan Loyd", "pos": "SG"}, {"name": "Isaiah Canaan", "pos": "SG"}, {"name": "Nico Laprovittola", "pos": "SG"}, {"name": "Giannoulis Larentzakis", "pos": "SG"}, {"name": "Shaquielle McKissic", "pos": "SG"},
        {"name": "Nikos Galis", "pos": "SG"}, {"name": "Darius Thompson", "pos": "SG"}, {"name": "Devin Booker", "pos": "SG"}, {"name": "Elijah Bryant", "pos": "SG"}, {"name": "Matt Thomas", "pos": "SG"},
        {"name": "Juhani Lehtonen", "pos": "SG"}, {"name": "Kaiser Gates", "pos": "SG"}, {"name": "Nikolaos Pappas", "pos": "SG"}, {"name": "Zisis Sarikopoulos", "pos": "SG"}, {"name": "Kostas Vasileiadis", "pos": "SG"},
        {"name": "Andreas Glyniadakis", "pos": "SG"}, {"name": "Panagiotis Kalaitzakis", "pos": "SG"}, {"name": "Nikos Chougkaz", "pos": "SG"}, {"name": "Lefteris Mantzoukas", "pos": "SG"}, {"name": "Fabien Causeur", "pos": "SG"},
        {"name": "Sergio Llull", "pos": "SG"}, {"name": "Rudy Fernandez", "pos": "SG"}, {"name": "Klemen Prepelic", "pos": "SG"}, {"name": "Jannik Franke", "pos": "SG"}, {"name": "Donta Hall", "pos": "SG"},
        {"name": "David Lighty", "pos": "SG"}, {"name": "Nando de Colo", "pos": "SG"}, {"name": "Yohanes Hoard", "pos": "SG"}, {"name": "Matthew Strazel", "pos": "SG"}, {"name": "Kymany Houinsou", "pos": "SG"},
        {"name": "Amine Noua", "pos": "SG"}, {"name": "Kalin Lucas", "pos": "SG"}, {"name": "Jaka Blazic", "pos": "SG"}, {"name": "Alexey Shved", "pos": "SG"}, {"name": "Dairis Bertans", "pos": "SG"},
        # SF (40)
        {"name": "Kostas Papanikolaou", "pos": "SF"}, {"name": "Mario Hezonja", "pos": "SF"}, {"name": "Shavon Shields", "pos": "SF"}, {"name": "Nigel Hayes-Davis", "pos": "SF"}, {"name": "Will Clyburn", "pos": "SF"},
        {"name": "Alpha Diallo", "pos": "SF"}, {"name": "Ioannis Papapetrou", "pos": "SF"}, {"name": "Bonzie Colson", "pos": "SF"}, {"name": "Jaron Blossomgame", "pos": "SF"}, {"name": "Tadas Sedekerskis", "pos": "SF"},
        {"name": "Nikos Rogkavopoulos", "pos": "SF"}, {"name": "Isaia Cordinier", "pos": "SF"}, {"name": "Stratos Perperoglou", "pos": "SF"}, {"name": "Antonis Fotsis", "pos": "SF"}, {"name": "Michalis Pelekanos", "pos": "SF"},
        {"name": "Dejan Davidovac", "pos": "SF"}, {"name": "Ognjen Dobric", "pos": "SF"}, {"name": "Rokas Giedraitis", "pos": "SF"}, {"name": "Edgaras Ulanovas", "pos": "SF"}, {"name": "Mindaugas Kuzminskas", "pos": "SF"},
        {"name": "Nikola Kalinic", "pos": "SF"}, {"name": "Vladimir Lucic", "pos": "SF"}, {"name": "Darrun Hilliard", "pos": "SF"}, {"name": "James Nunnally", "pos": "SF"}, {"name": "Deshaun Thomas", "pos": "SF"},
        {"name": "Rokas Jokubaitis", "pos": "SF"}, {"name": "Kyle Kuric", "pos": "SF"}, {"name": "Arnas Butkevicius", "pos": "SF"}, {"name": "Ignas Brazdeikis", "pos": "SF"}, {"name": "Jonas Valanciunas", "pos": "SF"},
        {"name": "Rokas Uzas", "pos": "SF"}, {"name": "Martynas Geben", "pos": "SF"}, {"name": "Mindaugas Lukauskis", "pos": "SF"}, {"name": "Simas Jasaitis", "pos": "SF"}, {"name": "Ramunas Siskauskas", "pos": "SF"},
        {"name": "Arturas Gudaitis", "pos": "SF"}, {"name": "Donatas Motiejunas", "pos": "SF"}, {"name": "Paulius Jankunas", "pos": "SF"}, {"name": "Linas Kleiza", "pos": "SF"}, {"name": "Janis Timma", "pos": "SF"},
        # PF (40)
        {"name": "Sasha Vezenkov", "pos": "PF"}, {"name": "Nikola Mirotic", "pos": "PF"}, {"name": "Dinos Mitoglou", "pos": "PF"}, {"name": "Alec Peters", "pos": "PF"}, {"name": "Tornike Shengelia", "pos": "PF"},
        {"name": "Johannes Voigtmann", "pos": "PF"}, {"name": "Rolands Smits", "pos": "PF"}, {"name": "Ch Moneke", "pos": "PF"}, {"name": "Jabari Parker", "pos": "PF"}, {"name": "Juancho Hernangomez", "pos": "PF"},
        {"name": "Dimitris Agravanis", "pos": "PF"}, {"name": "Kostas Tsartsaris", "pos": "PF"}, {"name": "Panagiotis Vassilopoulos", "pos": "PF"}, {"name": "James Webb III", "pos": "PF"}, {"name": "Amine Noua", "pos": "PF"},
        {"name": "Semi Ojeleye", "pos": "PF"}, {"name": "Damien Inglis", "pos": "PF"}, {"name": "Trey Thompkins", "pos": "PF"}, {"name": "Georgios Printezis", "pos": "PF"}, {"name": "Anthony Randolph", "pos": "PF"},
        {"name": "Tibor Pleiss", "pos": "PF"}, {"name": "Will Thomas", "pos": "PF"}, {"name": "Achille Polonara", "pos": "PF"}, {"name": "Jeff Brooks", "pos": "PF"}, {"name": "Malcolm Thomas", "pos": "PF"},
        {"name": "Jamel McLean", "pos": "PF"}, {"name": "Augustine Rubit", "pos": "PF"}, {"name": "Ben Bentil", "pos": "PF"}, {"name": "Zach LeDay", "pos": "PF"}, {"name": "Johannes Thiemann", "pos": "PF"},
        {"name": "Louis Olinde", "pos": "PF"}, {"name": "Yankuba Sima", "pos": "PF"}, {"name": "Joel Bolomboy", "pos": "PF"}, {"name": "Nikola Tanaskovic", "pos": "PF"}, {"name": "Luka Bozic", "pos": "PF"},
        {"name": "Dragan Bender", "pos": "PF"}, {"name": "Ante Tomic", "pos": "PF"}, {"name": "Bojan Dubljevic", "pos": "PF"}, {"name": "Fernando San Emeterio", "pos": "PF"}, {"name": "Kyle Hines", "pos": "PF"},
        # C (40)
        {"name": "Mathias Lessort", "pos": "C"}, {"name": "Walter Tavares", "pos": "C"}, {"name": "Nikola Milutinov", "pos": "C"}, {"name": "Jan Vesely", "pos": "C"}, {"name": "Georgios Papagiannis", "pos": "C"},
        {"name": "Donta Hall", "pos": "C"}, {"name": "Billy Hernangomez", "pos": "C"}, {"name": "Sertac Sanli", "pos": "C"}, {"name": "Bruno Caboclo", "pos": "C"}, {"name": "Oscar da Silva", "pos": "C"},
        {"name": "Sofoklis Schortsianitis", "pos": "C"}, {"name": "Giannis Bourousis", "pos": "C"}, {"name": "Loukas Mavrokefalidis", "pos": "C"}, {"name": "Zach Auguste", "pos": "C"}, {"name": "Kostas Antetokounmpo", "pos": "C"},
        {"name": "Youssoupha Fall", "pos": "C"}, {"name": "Tyrique Jones", "pos": "C"}, {"name": "Serge Ibaka", "pos": "C"}, {"name": "Ante Zizic", "pos": "C"}, {"name": "Kevarrius Hayes", "pos": "C"},
        {"name": "Alex Antetokounmpo", "pos": "C"}, {"name": "Georgios Bogris", "pos": "C"}, {"name": "Michalis Lountzis", "pos": "C"}, {"name": "Zisis Sarikopoulos", "pos": "C"}, {"name": "Bryant Dunston", "pos": "C"},
        {"name": "Alex Poythress", "pos": "C"}, {"name": "Tarik Black", "pos": "C"}, {"name": "Arturas Gudaitis", "pos": "C"}, {"name": "Yante Maten", "pos": "C"}, {"name": "Tonye Jekiri", "pos": "C"},
        {"name": "Josh Nebo", "pos": "C"}, {"name": "Vincent Poirier", "pos": "C"}, {"name": "John DiBartolomeo", "pos": "C"}, {"name": "Roman Sorkin", "pos": "C"}, {"name": "Jake Cohen", "pos": "C"},
        {"name": "Jasiel Rivero", "pos": "C"}, {"name": "Moustapha Fall", "pos": "C"}, {"name": "Georgios Kalaitzakis", "pos": "C"}, {"name": "Othelo Hunter", "pos": "C"}, {"name": "Aleksandar Vezenkov", "pos": "C"}
    ],
    "Ποδόσφαιρο": [
        # GK (40)
        {"name": "Alisson Becker", "pos": "GK"}, {"name": "Thibaut Courtois", "pos": "GK"}, {"name": "Marc-André ter Stegen", "pos": "GK"}, {"name": "Ederson", "pos": "GK"}, {"name": "Manuel Neuer", "pos": "GK"},
        {"name": "Gianluigi Donnarumma", "pos": "GK"}, {"name": "Mike Maignan", "pos": "GK"}, {"name": "Guglielmo Vicario", "pos": "GK"}, {"name": "David Raya", "pos": "GK"}, {"name": "Emiliano Martínez", "pos": "GK"},
        {"name": "Jan Oblak", "pos": "GK"}, {"name": "Yann Sommer", "pos": "GK"}, {"name": "Aaron Ramsdale", "pos": "GK"}, {"name": "Unai Simón", "pos": "GK"}, {"name": "Diogo Costa", "pos": "GK"},
        {"name": "Gregor Kobel", "pos": "GK"}, {"name": "Wojciech Szczęsny", "pos": "GK"}, {"name": "Alex Meret", "pos": "GK"}, {"name": "Jordan Pickford", "pos": "GK"}, {"name": "Andriy Lunin", "pos": "GK"},
        {"name": "Kepa Arrizabalaga", "pos": "GK"}, {"name": "Hugo Lloris", "pos": "GK"}, {"name": "David de Gea", "pos": "GK"}, {"name": "Keylor Navas", "pos": "GK"}, {"name": "Samir Handanovic", "pos": "GK"},
        {"name": "Claudio Bravo", "pos": "GK"}, {"name": "Bernd Leno", "pos": "GK"}, {"name": "Nick Pope", "pos": "GK"}, {"name": "Rui Patrício", "pos": "GK"}, {"name": "Lukáš Hrádecký", "pos": "GK"},
        {"name": "Dominik Livaković", "pos": "GK"}, {"name": "Predrag Rajković", "pos": "GK"}, {"name": "Odysseas Vlachodimos", "pos": "GK"}, {"name": "Alexandros Paschalakis", "pos": "GK"}, {"name": "Sokratis Dioudis", "pos": "GK"},
        {"name": "Thomas Strakosha", "pos": "GK"}, {"name": "Zack Steffen", "pos": "GK"}, {"name": "Matt Turner", "pos": "GK"}, {"name": "Sergio Rochet", "pos": "GK"}, {"name": "Guillermo Ochoa", "pos": "GK"},
        # DEF (50)
        {"name": "Virgil van Dijk", "pos": "DEF"}, {"name": "Ruben Dias", "pos": "DEF"}, {"name": "William Saliba", "pos": "DEF"}, {"name": "Antonio Rüdiger", "pos": "DEF"}, {"name": "John Stones", "pos": "DEF"},
        {"name": "Kyle Walker", "pos": "DEF"}, {"name": "Achraf Hakimi", "pos": "DEF"}, {"name": "Theo Hernandez", "pos": "DEF"}, {"name": "Federico Dimarco", "pos": "DEF"}, {"name": "Trent Alexander-Arnold", "pos": "DEF"},
        {"name": "Josko Gvardiol", "pos": "DEF"}, {"name": "Alejandro Grimaldo", "pos": "DEF"}, {"name": "Gabriel Magalhães", "pos": "DEF"}, {"name": "Ibrahima Konaté", "pos": "DEF"}, {"name": "Ronald Araújo", "pos": "DEF"},
        {"name": "Pau Cubarsí", "pos": "DEF"}, {"name": "Alessandro Bastoni", "pos": "DEF"}, {"name": "Benjamin Pavard", "pos": "DEF"}, {"name": "Dani Carvajal", "pos": "DEF"}, {"name": "Ferland Mendy", "pos": "DEF"},
        {"name": "Manuel Akanji", "pos": "DEF"}, {"name": "Nathan Aké", "pos": "DEF"}, {"name": "Matthijs de Ligt", "pos": "DEF"}, {"name": "Kim Min-jae", "pos": "DEF"}, {"name": "Lucas Digne", "pos": "DEF"},
        {"name": "Raphaël Varane", "pos": "DEF"}, {"name": "Thiago Silva", "pos": "DEF"}, {"name": "Marquinhos", "pos": "DEF"}, {"name": "Presnel Kimpembe", "pos": "DEF"}, {"name": "Lucas Hernández", "pos": "DEF"},
        {"name": "Dayot Upamecano", "pos": "DEF"}, {"name": "Jeremie Frimpong", "pos": "DEF"}, {"name": "Pervis Estupiñán", "pos": "DEF"}, {"name": "Reece James", "pos": "DEF"}, {"name": "Ben Chilwell", "pos": "DEF"},
        {"name": "Luke Shaw", "pos": "DEF"}, {"name": "Harry Maguire", "pos": "DEF"}, {"name": "Lisandro Martínez", "pos": "DEF"}, {"name": "Victor Lindelöf", "pos": "DEF"}, {"name": "Eric García", "pos": "DEF"},
        {"name": "Andreas Christensen", "pos": "DEF"}, {"name": "Jules Koundé", "pos": "DEF"}, {"name": "Inigo Martínez", "pos": "DEF"}, {"name": "César Azpilicueta", "pos": "DEF"}, {"name": "Stefan de Vrij", "pos": "DEF"},
        {"name": "Denzel Dumfries", "pos": "DEF"}, {"name": "Matteo Darmian", "pos": "DEF"}, {"name": "Francesco Acerbi", "pos": "DEF"}, {"name": "Gleison Bremer", "pos": "DEF"}, {"name": "Danilo", "pos": "DEF"},
        # MID (50)
        {"name": "Kevin De Bruyne", "pos": "MID"}, {"name": "Jude Bellingham", "pos": "MID"}, {"name": "Rodri", "pos": "MID"}, {"name": "Declan Rice", "pos": "MID"}, {"name": "Martin Ødegaard", "pos": "MID"},
        {"name": "Federico Valverde", "pos": "MID"}, {"name": "Toni Kroos", "pos": "MID"}, {"name": "Luka Modrić", "pos": "MID"}, {"name": "Bernardo Silva", "pos": "MID"}, {"name": "Bruno Fernandes", "pos": "MID"},
        {"name": "Florian Wirtz", "pos": "MID"}, {"name": "Jamal Musiala", "pos": "MID"}, {"name": "Pedri", "pos": "MID"}, {"name": "Gavi", "pos": "MID"}, {"name": "Frenkie de Jong", "pos": "MID"},
        {"name": "Alexis Mac Allister", "pos": "MID"}, {"name": "Enzo Fernández", "pos": "MID"}, {"name": "Moises Caicedo", "pos": "MID"}, {"name": "Eduardo Camavinga", "pos": "MID"}, {"name": "Aurélien Tchouaméni", "pos": "MID"},
        {"name": "Hakan Çalhanoğlu", "pos": "MID"}, {"name": "Nicolo Barella", "pos": "MID"}, {"name": "Joshua Kimmich", "pos": "MID"}, {"name": "Leon Goretzka", "pos": "MID"}, {"name": "Cole Palmer", "pos": "MID"},
        {"name": "Ilkay Gündoğan", "pos": "MID"}, {"name": "Casemiro", "pos": "MID"}, {"name": "Christian Eriksen", "pos": "MID"}, {"name": "Mason Mount", "pos": "MID"}, {"name": "James Maddison", "pos": "MID"},
        {"name": "Dominik Szoboszlai", "pos": "MID"}, {"name": "Conor Gallagher", "pos": "MID"}, {"name": "Thiago Alcântara", "pos": "MID"}, {"name": "Fabinho", "pos": "MID"}, {"name": "Jordan Henderson", "pos": "MID"},
        {"name": "N'Golo Kanté", "pos": "MID"}, {"name": "Paul Pogba", "pos": "MID"}, {"name": "Marco Verratti", "pos": "MID"}, {"name": "Georginio Wijnaldum", "pos": "MID"}, {"name": "Sergej Milinković-Savić", "pos": "MID"},
        {"name": "Piotr Zieliński", "pos": "MID"}, {"name": "Stanislav Lobotka", "pos": "MID"}, {"name": "Davide Frattesi", "pos": "MID"}, {"name": "Henrikh Mkhitaryan", "pos": "MID"}, {"name": "Teun Koopmeiners", "pos": "MID"},
        {"name": "Lucas Paquetá", "pos": "MID"}, {"name": "Bruno Guimarães", "pos": "MID"}, {"name": "Joëlinton", "pos": "MID"}, {"name": "Sandro Tonali", "pos": "MID"}, {"name": "Boubacar Kamara", "pos": "MID"},
        # ATK (60)
        {"name": "Kylian Mbappé", "pos": "ATK"}, {"name": "Erling Haaland", "pos": "ATK"}, {"name": "Lionel Messi", "pos": "ATK"}, {"name": "Cristiano Ronaldo", "pos": "ATK"}, {"name": "Vinícius Júnior", "pos": "ATK"},
        {"name": "Harry Kane", "pos": "ATK"}, {"name": "Mohamed Salah", "pos": "ATK"}, {"name": "Bukayo Saka", "pos": "ATK"}, {"name": "Phil Foden", "pos": "ATK"}, {"name": "Antoine Griezmann", "pos": "ATK"},
        {"name": "Lautaro Martínez", "pos": "ATK"}, {"name": "Son Heung-min", "pos": "ATK"}, {"name": "Rafael Leão", "pos": "ATK"}, {"name": "Victor Osimhen", "pos": "ATK"}, {"name": "Khvicha Kvaratskhelia", "pos": "ATK"},
        {"name": "Rodrygo", "pos": "ATK"}, {"name": "Gabriel Martinelli", "pos": "ATK"}, {"name": "Ollie Watkins", "pos": "ATK"}, {"name": "Alexander Isak", "pos": "ATK"}, {"name": "Darwin Núñez", "pos": "ATK"},
        {"name": "Julian Alvarez", "pos": "ATK"}, {"name": "Marcus Rashford", "pos": "ATK"}, {"name": "Jack Grealish", "pos": "ATK"}, {"name": "Dušan Vlahović", "pos": "ATK"}, {"name": "Romelu Lukaku", "pos": "ATK"},
        {"name": "Robert Lewandowski", "pos": "ATK"}, {"name": "Lamine Yamal", "pos": "ATK"}, {"name": "Endrick", "pos": "ATK"}, {"name": "Viktor Gyökeres", "pos": "ATK"}, {"name": "Benjamin Šeško", "pos": "ATK"},
        {"name": "Karim Benzema", "pos": "ATK"}, {"name": "Neymar Jr.", "pos": "ATK"}, {"name": "Sadio Mané", "pos": "ATK"}, {"name": "Roberto Firmino", "pos": "ATK"}, {"name": "Gabriel Jesus", "pos": "ATK"},
        {"name": "Richarlison", "pos": "ATK"}, {"name": "Richarlison", "pos": "ATK"}, {"name": "Alejandro Garnacho", "pos": "ATK"}, {"name": "Rasmus Højlund", "pos": "ATK"}, {"name": "Marcus Thuram", "pos": "ATK"},
        {"name": "Marko Arnautovic", "pos": "ATK"}, {"name": "Alexis Sánchez", "pos": "ATK"}, {"name": "Ángel Di María", "pos": "ATK"}, {"name": "Paulo Dybala", "pos": "ATK"}, {"name": "Federico Chiesa", "pos": "ATK"},
        {"name": "Domenico Berardi", "pos": "ATK"}, {"name": "Ciro Immobile", "pos": "ATK"}, {"name": "Gianluca Scamacca", "pos": "ATK"}, {"name": "Mateo Retegui", "pos": "ATK"}, {"name": "Giacomo Raspadori", "pos": "ATK"},
        {"name": "Olivier Giroud", "pos": "ATK"}, {"name": "Christian Pulisic", "pos": "ATK"}, {"name": "Noah Okafor", "pos": "ATK"}, {"name": "Tammy Abraham", "pos": "ATK"}, {"name": "Luka Jović", "pos": "ATK"},
        {"name": "Álvaro Morata", "pos": "ATK"}, {"name": "Ferran Torres", "pos": "ATK"}, {"name": "Ansu Fati", "pos": "ATK"}, {"name": "Raphinha", "pos": "ATK"}, {"name": "Joselu", "pos": "ATK"}
    ]
}
else:
    # --- ΠΑΙΧΝΙΔΙ ΣΕ ΕΞΕΛΙΞΗ ---
    friends = get_db("friends", [])
    host = get_db("host")
    wallets = get_db("wallets", {})
    rosters = get_db("rosters", {})
    curr_p = get_db("curr_p")
    curr_bid = get_db("curr_bid", 0)
    highest_bidder = get_db("highest_bidder", "Κανένας")
    
    my_name = st.session_state.get('my_name')
    
    st.title("🔥 DRAFT FLOOR")
    
    # Ασφαλής έλεγχος σύνδεσης χρήστη
    if not my_name or not wallets or my_name not in wallets:
        st.warning("⚠️ Χάθηκε η σύνδεση του ονόματός σου στη βάση δεδομένων.")
        new_n = st.text_input("Γράψε ξανά το όνομα σου για επανασύνδεση:")
        if st.button("🔄 ΕΠΑΝΑΣΥΝΔΕΣΗ"):
            if new_n:
                st.session_state.my_name = new_n
                if new_n not in friends:
                    friends.append(new_n)
                    set_db("friends", friends)
                if new_n not in wallets:
                    wallets[new_n] = 20
                    set_db("wallets", wallets)
                if new_n not in rosters:
                    rosters[new_n] = []
                    set_db("rosters", rosters)
                st.rerun()
    else:
        st.write(f"👤 Εσύ: **{my_name}** | 💰: {wallets[my_name]}€")

        # Μόνο ο Host βλέπει τα κουμπιά ελέγχου
        if host == my_name:
            if curr_p is None:
                if st.button("🎯 ΒΓΑΛΕ ΠΑΙΚΤΗ"):
                    pool = get_db("pool", [])
                    if pool:
                        set_db("curr_p", pool.pop(0))
                        set_db("pool", pool)
                        st.rerun()
            else:
                if st.button("🔨 ΚΑΤΟΧΥΡΩΣΗ"):
                    if highest_bidder != "Κανένας":
                        wallets[highest_bidder] -= curr_bid
                        rosters[highest_bidder].append(curr_p)
                        set_db("wallets", wallets)
                        set_db("rosters", rosters)
                    pool = get_db("pool", [])
                    if pool:
                        set_db("curr_p", pool.pop(0))
                        set_db("pool", pool)
                        set_db("curr_bid", 0)
                        set_db("highest_bidder", "Κανένας")
                    else:
                        set_db("curr_p", None)
                    st.rerun()

        # Εμφάνιση παίκτη και Bidding
        if curr_p:
            st.info(f"Σε δημοπρασία: {curr_p['name']} ({curr_p['pos']})")
            st.write(f"👑 Υψηλότερο bid: {curr_bid}€ από {highest_bidder}")
            
            max_v = wallets[my_name]
            if max_v > curr_bid:
                bid = st.number_input("💵 Πόσα δίνεις;", min_value=curr_bid+1, max_value=max_v, value=curr_bid+1)
                if st.button("⚡ ΥΠΟΒΟΛΗ BID"):
                    set_db("curr_bid", bid)
                    set_db("highest_bidder", my_name)
                    st.rerun()
            else:
                st.warning("⚠️ Δεν έχεις χρήματα για bid.")

        # Εμφάνιση ρόστερ όλων
        st.write("---")
        st.subheader("📊 Ομάδες:")
        for f in friends:
            r_list = ", ".join([p['name'] for p in rosters.get(f, [])])
            w_val = wallets.get(f, 20)
            st.write(f"**{f}**: {r_list} (💰{w_val}€)")
=======
import os
import random
import sqlite3
import streamlit as st

DB_FILE = "draft_game_v5.db"

def init_db():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS game_state (key TEXT PRIMARY KEY, value TEXT)")
    conn.commit()
    conn.close()

def get_db(key, default=None):
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("SELECT value FROM game_state WHERE key = ?", (key,))
    row = c.fetchone()
    conn.close()
    return eval(row[0]) if row else default

def set_db(key, value):
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO game_state (key, value) VALUES (?, ?)", (key, repr(value)))
    conn.commit()
    conn.close()

init_db()
DATABASE = {
    "NBA": [
        # PG (40)
        {"name": "Steph Curry", "pos": "PG"}, {"name": "Luka Doncic", "pos": "PG"}, {"name": "Shai Gilgeous-Alexander", "pos": "PG"}, {"name": "Trae Young", "pos": "PG"}, {"name": "Ja Morant", "pos": "PG"},
        {"name": "Tyrese Haliburton", "pos": "PG"}, {"name": "De'Aaron Fox", "pos": "PG"}, {"name": "Jalen Brunson", "pos": "PG"}, {"name": "Damian Lillard", "pos": "PG"}, {"name": "Kyrie Irving", "pos": "PG"},
        {"name": "Darius Garland", "pos": "PG"}, {"name": "Cade Cunningham", "pos": "PG"}, {"name": "LaMelo Ball", "pos": "PG"}, {"name": "Scoot Henderson", "pos": "PG"}, {"name": "Fred VanVleet", "pos": "PG"},
        {"name": "Chris Paul", "pos": "PG"}, {"name": "Russell Westbrook", "pos": "PG"}, {"name": "Jrue Holiday", "pos": "PG"}, {"name": "Derrick White", "pos": "PG"}, {"name": "Mike Conley", "pos": "PG"},
        {"name": "Tyus Jones", "pos": "PG"}, {"name": "Cole Anthony", "pos": "PG"}, {"name": "Markelle Fultz", "pos": "PG"}, {"name": "Keyonte George", "pos": "PG"}, {"name": "Amen Thompson", "pos": "PG"},
        {"name": "Marcus Smart", "pos": "PG"}, {"name": "Malcolm Brogdon", "pos": "PG"}, {"name": "Immanuel Quickley", "pos": "PG"}, {"name": "Josh Giddey", "pos": "PG"}, {"name": "Lu Dort", "pos": "PG"},
        {"name": "Alex Caruso", "pos": "PG"}, {"name": "Tre Jones", "pos": "PG"}, {"name": "Dennis Schroder", "pos": "PG"}, {"name": "Pat Beverley", "pos": "PG"}, {"name": "Gabe Vincent", "pos": "PG"},
        {"name": "Jevon Carter", "pos": "PG"}, {"name": "Delon Wright", "pos": "PG"}, {"name": "Payton Pritchard", "pos": "PG"}, {"name": "Jose Alvarado", "pos": "PG"}, {"name": "Vasilije Micic", "pos": "PG"},
        # SG (40)
        {"name": "Devin Booker", "pos": "SG"}, {"name": "Donovan Mitchell", "pos": "SG"}, {"name": "Anthony Edwards", "pos": "SG"}, {"name": "Jaylen Brown", "pos": "SG"}, {"name": "Zach LaVine", "pos": "SG"},
        {"name": "Bradley Beal", "pos": "SG"}, {"name": "Tyler Herro", "pos": "SG"}, {"name": "Anfernee Simons", "pos": "SG"}, {"name": "Jordan Poole", "pos": "SG"}, {"name": "Austin Reaves", "pos": "SG"},
        {"name": "Desmond Bane", "pos": "SG"}, {"name": "Malik Monk", "pos": "SG"}, {"name": "Klay Thompson", "pos": "SG"}, {"name": "Gary Trent Jr.", "pos": "SG"}, {"name": "Buddy Hield", "pos": "SG"},
        {"name": "Caris LeVert", "pos": "SG"}, {"name": "Norman Powell", "pos": "SG"}, {"name": "Bennedict Mathurin", "pos": "SG"}, {"name": "Shaedon Sharpe", "pos": "SG"}, {"name": "Brandin Podziemski", "pos": "SG"},
        {"name": "Grayson Allen", "pos": "SG"}, {"name": "Bogdan Bogdanovic", "pos": "SG"}, {"name": "Donte DiVincenzo", "pos": "SG"}, {"name": "Lonnie Walker IV", "pos": "SG"}, {"name": "Cam Thomas", "pos": "SG"},
        {"name": "AJ Griffin", "pos": "SG"}, {"name": "Max Strus", "pos": "SG"}, {"name": "Sam Hauser", "pos": "SG"}, {"name": "Pat Connaughton", "pos": "SG"}, {"name": "Josh Hart", "pos": "SG"},
        {"name": "Alec Burks", "pos": "SG"}, {"name": "Chris Duarte", "pos": "SG"}, {"name": "Terance Mann", "pos": "SG"}, {"name": "Jaden Ivey", "pos": "SG"}, {"name": "Ben Mathurin", "pos": "SG"},
        {"name": "Moses Moody", "pos": "SG"}, {"name": "Malik Beasley", "pos": "SG"}, {"name": "Seth Curry", "pos": "SG"}, {"name": "Damion Lee", "pos": "SG"}, {"name": "Shake Milton", "pos": "SG"},
        # SF (40)
        {"name": "LeBron James", "pos": "SF"}, {"name": "Kevin Durant", "pos": "SF"}, {"name": "Jayson Tatum", "pos": "SF"}, {"name": "Jimmy Butler", "pos": "SF"}, {"name": "Kawhi Leonard", "pos": "SF"},
        {"name": "Paul George", "pos": "SF"}, {"name": "Mikal Bridges", "pos": "SF"}, {"name": "OG Anunoby", "pos": "SF"}, {"name": "Brandon Ingram", "pos": "SF"}, {"name": "DeMar DeRozan", "pos": "SF"},
        {"name": "Michael Porter Jr.", "pos": "SF"}, {"name": "Franz Wagner", "pos": "SF"}, {"name": "Scottie Barnes", "pos": "SF"}, {"name": "Harrison Barnes", "pos": "SF"}, {"name": "Andrew Wiggins", "pos": "SF"},
        {"name": "Trey Murphy III", "pos": "SF"}, {"name": "Gordon Hayward", "pos": "SF"}, {"name": "Dillon Brooks", "pos": "SF"}, {"name": "Herb Jones", "pos": "SF"}, {"name": "Jalen Williams", "pos": "SF"},
        {"name": "De'Andre Hunter", "pos": "SF"}, {"name": "Saddiq Bey", "pos": "SF"}, {"name": "Caleb Martin", "pos": "SF"}, {"name": "Jae Crowder", "pos": "SF"}, {"name": "Rui Hachimura", "pos": "SF"},
        {"name": "Taurean Prince", "pos": "SF"}, {"name": "Naji Marshall", "pos": "SF"}, {"name": "Duncan Robinson", "pos": "SF"}, {"name": "Haywood Highsmith", "pos": "SF"}, {"name": "Kenrich Williams", "pos": "SF"},
        {"name": "Julian Champagnie", "pos": "SF"}, {"name": "Otto Porter Jr.", "pos": "SF"}, {"name": "Cedi Osman", "pos": "SF"}, {"name": "TJ Warren", "pos": "SF"}, {"name": "Keon Johnson", "pos": "SF"},
        {"name": "Peyton Watson", "pos": "SF"}, {"name": "Julian Phillips", "pos": "SF"}, {"name": "Jarace Walker", "pos": "SF"}, {"name": "Toumani Camara", "pos": "SF"}, {"name": "Ausar Thompson", "pos": "SF"},
        # PF (40)
        {"name": "Giannis Antetokounmpo", "pos": "PF"}, {"name": "Anthony Davis", "pos": "PF"}, {"name": "Zion Williamson", "pos": "PF"}, {"name": "Paolo Banchero", "pos": "PF"}, {"name": "Lauri Markkanen", "pos": "PF"},
        {"name": "Pascal Siakam", "pos": "PF"}, {"name": "Julius Randle", "pos": "PF"}, {"name": "Karl-Anthony Towns", "pos": "PF"}, {"name": "Draymond Green", "pos": "PF"}, {"name": "Aaron Gordon", "pos": "PF"},
        {"name": "Khris Middleton", "pos": "PF"}, {"name": "John Collins", "pos": "PF"}, {"name": "Bobby Portis", "pos": "PF"}, {"name": "PJ Washington", "pos": "PF"}, {"name": "Jabari Smith Jr.", "pos": "PF"},
        {"name": "Keegan Murray", "pos": "PF"}, {"name": "Jerami Grant", "pos": "PF"}, {"name": "Kyle Kuzma", "pos": "PF"}, {"name": "Jonathan Kuminga", "pos": "PF"}, {"name": "Dorian Finney-Smith", "pos": "PF"},
        {"name": "Grant Williams", "pos": "PF"}, {"name": "Naz Reid", "pos": "PF"}, {"name": "Jalen Smith", "pos": "PF"}, {"name": "Obi Toppin", "pos": "PF"}, {"name": "Taylor Hendricks", "pos": "PF"},
        {"name": "Davis Bertans", "pos": "PF"}, {"name": "Maxi Kleber", "pos": "PF"}, {"name": "Kelly Olynyk", "pos": "PF"}, {"name": "Santi Aldama", "pos": "PF"}, {"name": "Dean Wade", "pos": "PF"},
        {"name": "Xavier Tillman", "pos": "PF"}, {"name": "Trendon Watford", "pos": "PF"}, {"name": "Noah Clowney", "pos": "PF"}, {"name": "Kenneth Lofton Jr.", "pos": "PF"}, {"name": "Gui Santos", "pos": "PF"},
        {"name": "Garrison Mathews", "pos": "PF"}, {"name": "Anthony Black", "pos": "PF"}, {"name": "Bilal Coulibaly", "pos": "PF"}, {"name": "Jarace Walker", "pos": "PF"}, {"name": "Saben Lee", "pos": "PF"},
        # C (40)
        {"name": "Nikola Jokic", "pos": "C"}, {"name": "Joel Embiid", "pos": "C"}, {"name": "Victor Wembanyama", "pos": "C"}, {"name": "Domantas Sabonis", "pos": "C"}, {"name": "Bam Adebayo", "pos": "C"},
        {"name": "Rudy Gobert", "pos": "C"}, {"name": "Chet Holmgren", "pos": "C"}, {"name": "Myles Turner", "pos": "C"}, {"name": "Jarrett Allen", "pos": "C"}, {"name": "Evan Mobley", "pos": "C"},
        {"name": "Nikola Vucevic", "pos": "C"}, {"name": "Deandre Ayton", "pos": "C"}, {"name": "Clint Capela", "pos": "C"}, {"name": "Brook Lopez", "pos": "C"}, {"name": "Alperen Sengun", "pos": "C"},
        {"name": "Jusuf Nurkic", "pos": "C"}, {"name": "Steven Adams", "pos": "C"}, {"name": "Walker Kessler", "pos": "C"}, {"name": "Mark Williams", "pos": "C"}, {"name": "Daniel Gafford", "pos": "C"},
        {"name": "Dereck Lively II", "pos": "C"}, {"name": "Trayce Jackson-Davis", "pos": "C"}, {"name": "Nick Richards", "pos": "C"}, {"name": "Day'Ron Sharpe", "pos": "C"}, {"name": "Andre Drummond", "pos": "C"},
        {"name": "Mason Plumlee", "pos": "C"}, {"name": "Dwight Powell", "pos": "C"}, {"name": "Bismack Biyombo", "pos": "C"}, {"name": "Alex Len", "pos": "C"}, {"name": "Goga Bitadze", "pos": "C"},
        {"name": "Jeremiah Robinson-Earl", "pos": "C"}, {"name": "Mo Bamba", "pos": "C"}, {"name": "Zach Collins", "pos": "C"}, {"name": "Christian Wood", "pos": "C"}, {"name": "Dario Saric", "pos": "C"},
        {"name": "Luka Garza", "pos": "C"}, {"name": "Tristan Thompson", "pos": "C"}, {"name": "Robin Lopez", "pos": "C"}, {"name": "Boban Marjanovic", "pos": "C"}, {"name": "DeAndre Jordan", "pos": "C"}
    ],
    "EuroLeague": [
        # PG (40)
        {"name": "Kostas Sloukas", "pos": "PG"}, {"name": "Mike James", "pos": "PG"}, {"name": "Shane Larkin", "pos": "PG"}, {"name": "Facundo Campazzo", "pos": "PG"}, {"name": "Thomas Walkup", "pos": "PG"},
        {"name": "Lorenzo Brown", "pos": "PG"}, {"name": "Nick Calathes", "pos": "PG"}, {"name": "Nigel Williams-Goss", "pos": "PG"}, {"name": "Luca Vildoza", "pos": "PG"}, {"name": "Keenan Evans", "pos": "PG"},
        {"name": "TJ Shorts", "pos": "PG"}, {"name": "Sylvain Francisco", "pos": "PG"}, {"name": "Yam Madar", "pos": "PG"}, {"name": "Rokas Jokubaitis", "pos": "PG"}, {"name": "Yago dos Santos", "pos": "PG"},
        {"name": "Markus Howard", "pos": "PG"}, {"name": "Carsen Edwards", "pos": "PG"}, {"name": "Nadir Hifi", "pos": "PG"}, {"name": "Vassilis Spanoulis", "pos": "PG"}, {"name": "Dimitris Diamantidis", "pos": "PG"},
        {"name": "Theodoros Papaloukas", "pos": "PG"}, {"name": "Nikos Zisis", "pos": "PG"}, {"name": "Vangelis Mantzaris", "pos": "PG"}, {"name": "Lefteris Bochoridis", "pos": "PG"}, {"name": "Dimitris Moraitis", "pos": "PG"},
        {"name": "Vassilis Xanthopoulos", "pos": "PG"}, {"name": "Vassilis Mouratos", "pos": "PG"}, {"name": "Neoklis Avdalas", "pos": "PG"}, {"name": "Paris Lee", "pos": "PG"}, {"name": "Nate Wolters", "pos": "PG"},
        {"name": "Pierria Henry", "pos": "PG"}, {"name": "Chris Jones", "pos": "PG"}, {"name": "Milos Teodosic", "pos": "PG"}, {"name": "Neno Dimitrijevic", "pos": "PG"}, {"name": "Devon Hall", "pos": "PG"},
        {"name": "Maodo Lo", "pos": "PG"}, {"name": "Kamil Sipahi", "pos": "PG"}, {"name": "Kanter Ozdemiroglu", "pos": "PG"}, {"name": "Thomas Heurtel", "pos": "PG"}, {"name": "Leo Westermann", "pos": "PG"},
        # SG (40)
        {"name": "Kendrick Nunn", "pos": "SG"}, {"name": "Wade Baldwin", "pos": "SG"}, {"name": "Tyler Dorsey", "pos": "SG"}, {"name": "Scottie Wilbekin", "pos": "SG"}, {"name": "Marko Guduric", "pos": "SG"},
        {"name": "Jordan Loyd", "pos": "SG"}, {"name": "Isaiah Canaan", "pos": "SG"}, {"name": "Nico Laprovittola", "pos": "SG"}, {"name": "Giannoulis Larentzakis", "pos": "SG"}, {"name": "Shaquielle McKissic", "pos": "SG"},
        {"name": "Nikos Galis", "pos": "SG"}, {"name": "Darius Thompson", "pos": "SG"}, {"name": "Devin Booker", "pos": "SG"}, {"name": "Elijah Bryant", "pos": "SG"}, {"name": "Matt Thomas", "pos": "SG"},
        {"name": "Juhani Lehtonen", "pos": "SG"}, {"name": "Kaiser Gates", "pos": "SG"}, {"name": "Nikolaos Pappas", "pos": "SG"}, {"name": "Zisis Sarikopoulos", "pos": "SG"}, {"name": "Kostas Vasileiadis", "pos": "SG"},
        {"name": "Andreas Glyniadakis", "pos": "SG"}, {"name": "Panagiotis Kalaitzakis", "pos": "SG"}, {"name": "Nikos Chougkaz", "pos": "SG"}, {"name": "Lefteris Mantzoukas", "pos": "SG"}, {"name": "Fabien Causeur", "pos": "SG"},
        {"name": "Sergio Llull", "pos": "SG"}, {"name": "Rudy Fernandez", "pos": "SG"}, {"name": "Klemen Prepelic", "pos": "SG"}, {"name": "Jannik Franke", "pos": "SG"}, {"name": "Donta Hall", "pos": "SG"},
        {"name": "David Lighty", "pos": "SG"}, {"name": "Nando de Colo", "pos": "SG"}, {"name": "Yohanes Hoard", "pos": "SG"}, {"name": "Matthew Strazel", "pos": "SG"}, {"name": "Kymany Houinsou", "pos": "SG"},
        {"name": "Amine Noua", "pos": "SG"}, {"name": "Kalin Lucas", "pos": "SG"}, {"name": "Jaka Blazic", "pos": "SG"}, {"name": "Alexey Shved", "pos": "SG"}, {"name": "Dairis Bertans", "pos": "SG"},
        # SF (40)
        {"name": "Kostas Papanikolaou", "pos": "SF"}, {"name": "Mario Hezonja", "pos": "SF"}, {"name": "Shavon Shields", "pos": "SF"}, {"name": "Nigel Hayes-Davis", "pos": "SF"}, {"name": "Will Clyburn", "pos": "SF"},
        {"name": "Alpha Diallo", "pos": "SF"}, {"name": "Ioannis Papapetrou", "pos": "SF"}, {"name": "Bonzie Colson", "pos": "SF"}, {"name": "Jaron Blossomgame", "pos": "SF"}, {"name": "Tadas Sedekerskis", "pos": "SF"},
        {"name": "Nikos Rogkavopoulos", "pos": "SF"}, {"name": "Isaia Cordinier", "pos": "SF"}, {"name": "Stratos Perperoglou", "pos": "SF"}, {"name": "Antonis Fotsis", "pos": "SF"}, {"name": "Michalis Pelekanos", "pos": "SF"},
        {"name": "Dejan Davidovac", "pos": "SF"}, {"name": "Ognjen Dobric", "pos": "SF"}, {"name": "Rokas Giedraitis", "pos": "SF"}, {"name": "Edgaras Ulanovas", "pos": "SF"}, {"name": "Mindaugas Kuzminskas", "pos": "SF"},
        {"name": "Nikola Kalinic", "pos": "SF"}, {"name": "Vladimir Lucic", "pos": "SF"}, {"name": "Darrun Hilliard", "pos": "SF"}, {"name": "James Nunnally", "pos": "SF"}, {"name": "Deshaun Thomas", "pos": "SF"},
        {"name": "Rokas Jokubaitis", "pos": "SF"}, {"name": "Kyle Kuric", "pos": "SF"}, {"name": "Arnas Butkevicius", "pos": "SF"}, {"name": "Ignas Brazdeikis", "pos": "SF"}, {"name": "Jonas Valanciunas", "pos": "SF"},
        {"name": "Rokas Uzas", "pos": "SF"}, {"name": "Martynas Geben", "pos": "SF"}, {"name": "Mindaugas Lukauskis", "pos": "SF"}, {"name": "Simas Jasaitis", "pos": "SF"}, {"name": "Ramunas Siskauskas", "pos": "SF"},
        {"name": "Arturas Gudaitis", "pos": "SF"}, {"name": "Donatas Motiejunas", "pos": "SF"}, {"name": "Paulius Jankunas", "pos": "SF"}, {"name": "Linas Kleiza", "pos": "SF"}, {"name": "Janis Timma", "pos": "SF"},
        # PF (40)
        {"name": "Sasha Vezenkov", "pos": "PF"}, {"name": "Nikola Mirotic", "pos": "PF"}, {"name": "Dinos Mitoglou", "pos": "PF"}, {"name": "Alec Peters", "pos": "PF"}, {"name": "Tornike Shengelia", "pos": "PF"},
        {"name": "Johannes Voigtmann", "pos": "PF"}, {"name": "Rolands Smits", "pos": "PF"}, {"name": "Ch Moneke", "pos": "PF"}, {"name": "Jabari Parker", "pos": "PF"}, {"name": "Juancho Hernangomez", "pos": "PF"},
        {"name": "Dimitris Agravanis", "pos": "PF"}, {"name": "Kostas Tsartsaris", "pos": "PF"}, {"name": "Panagiotis Vassilopoulos", "pos": "PF"}, {"name": "James Webb III", "pos": "PF"}, {"name": "Amine Noua", "pos": "PF"},
        {"name": "Semi Ojeleye", "pos": "PF"}, {"name": "Damien Inglis", "pos": "PF"}, {"name": "Trey Thompkins", "pos": "PF"}, {"name": "Georgios Printezis", "pos": "PF"}, {"name": "Anthony Randolph", "pos": "PF"},
        {"name": "Tibor Pleiss", "pos": "PF"}, {"name": "Will Thomas", "pos": "PF"}, {"name": "Achille Polonara", "pos": "PF"}, {"name": "Jeff Brooks", "pos": "PF"}, {"name": "Malcolm Thomas", "pos": "PF"},
        {"name": "Jamel McLean", "pos": "PF"}, {"name": "Augustine Rubit", "pos": "PF"}, {"name": "Ben Bentil", "pos": "PF"}, {"name": "Zach LeDay", "pos": "PF"}, {"name": "Johannes Thiemann", "pos": "PF"},
        {"name": "Louis Olinde", "pos": "PF"}, {"name": "Yankuba Sima", "pos": "PF"}, {"name": "Joel Bolomboy", "pos": "PF"}, {"name": "Nikola Tanaskovic", "pos": "PF"}, {"name": "Luka Bozic", "pos": "PF"},
        {"name": "Dragan Bender", "pos": "PF"}, {"name": "Ante Tomic", "pos": "PF"}, {"name": "Bojan Dubljevic", "pos": "PF"}, {"name": "Fernando San Emeterio", "pos": "PF"}, {"name": "Kyle Hines", "pos": "PF"},
        # C (40)
        {"name": "Mathias Lessort", "pos": "C"}, {"name": "Walter Tavares", "pos": "C"}, {"name": "Nikola Milutinov", "pos": "C"}, {"name": "Jan Vesely", "pos": "C"}, {"name": "Georgios Papagiannis", "pos": "C"},
        {"name": "Donta Hall", "pos": "C"}, {"name": "Billy Hernangomez", "pos": "C"}, {"name": "Sertac Sanli", "pos": "C"}, {"name": "Bruno Caboclo", "pos": "C"}, {"name": "Oscar da Silva", "pos": "C"},
        {"name": "Sofoklis Schortsianitis", "pos": "C"}, {"name": "Giannis Bourousis", "pos": "C"}, {"name": "Loukas Mavrokefalidis", "pos": "C"}, {"name": "Zach Auguste", "pos": "C"}, {"name": "Kostas Antetokounmpo", "pos": "C"},
        {"name": "Youssoupha Fall", "pos": "C"}, {"name": "Tyrique Jones", "pos": "C"}, {"name": "Serge Ibaka", "pos": "C"}, {"name": "Ante Zizic", "pos": "C"}, {"name": "Kevarrius Hayes", "pos": "C"},
        {"name": "Alex Antetokounmpo", "pos": "C"}, {"name": "Georgios Bogris", "pos": "C"}, {"name": "Michalis Lountzis", "pos": "C"}, {"name": "Zisis Sarikopoulos", "pos": "C"}, {"name": "Bryant Dunston", "pos": "C"},
        {"name": "Alex Poythress", "pos": "C"}, {"name": "Tarik Black", "pos": "C"}, {"name": "Arturas Gudaitis", "pos": "C"}, {"name": "Yante Maten", "pos": "C"}, {"name": "Tonye Jekiri", "pos": "C"},
        {"name": "Josh Nebo", "pos": "C"}, {"name": "Vincent Poirier", "pos": "C"}, {"name": "John DiBartolomeo", "pos": "C"}, {"name": "Roman Sorkin", "pos": "C"}, {"name": "Jake Cohen", "pos": "C"},
        {"name": "Jasiel Rivero", "pos": "C"}, {"name": "Moustapha Fall", "pos": "C"}, {"name": "Georgios Kalaitzakis", "pos": "C"}, {"name": "Othelo Hunter", "pos": "C"}, {"name": "Aleksandar Vezenkov", "pos": "C"}
    ],
    "Ποδόσφαιρο": [
        # GK (40)
        {"name": "Alisson Becker", "pos": "GK"}, {"name": "Thibaut Courtois", "pos": "GK"}, {"name": "Marc-André ter Stegen", "pos": "GK"}, {"name": "Ederson", "pos": "GK"}, {"name": "Manuel Neuer", "pos": "GK"},
        {"name": "Gianluigi Donnarumma", "pos": "GK"}, {"name": "Mike Maignan", "pos": "GK"}, {"name": "Guglielmo Vicario", "pos": "GK"}, {"name": "David Raya", "pos": "GK"}, {"name": "Emiliano Martínez", "pos": "GK"},
        {"name": "Jan Oblak", "pos": "GK"}, {"name": "Yann Sommer", "pos": "GK"}, {"name": "Aaron Ramsdale", "pos": "GK"}, {"name": "Unai Simón", "pos": "GK"}, {"name": "Diogo Costa", "pos": "GK"},
        {"name": "Gregor Kobel", "pos": "GK"}, {"name": "Wojciech Szczęsny", "pos": "GK"}, {"name": "Alex Meret", "pos": "GK"}, {"name": "Jordan Pickford", "pos": "GK"}, {"name": "Andriy Lunin", "pos": "GK"},
        {"name": "Kepa Arrizabalaga", "pos": "GK"}, {"name": "Hugo Lloris", "pos": "GK"}, {"name": "David de Gea", "pos": "GK"}, {"name": "Keylor Navas", "pos": "GK"}, {"name": "Samir Handanovic", "pos": "GK"},
        {"name": "Claudio Bravo", "pos": "GK"}, {"name": "Bernd Leno", "pos": "GK"}, {"name": "Nick Pope", "pos": "GK"}, {"name": "Rui Patrício", "pos": "GK"}, {"name": "Lukáš Hrádecký", "pos": "GK"},
        {"name": "Dominik Livaković", "pos": "GK"}, {"name": "Predrag Rajković", "pos": "GK"}, {"name": "Odysseas Vlachodimos", "pos": "GK"}, {"name": "Alexandros Paschalakis", "pos": "GK"}, {"name": "Sokratis Dioudis", "pos": "GK"},
        {"name": "Thomas Strakosha", "pos": "GK"}, {"name": "Zack Steffen", "pos": "GK"}, {"name": "Matt Turner", "pos": "GK"}, {"name": "Sergio Rochet", "pos": "GK"}, {"name": "Guillermo Ochoa", "pos": "GK"},
        # DEF (50)
        {"name": "Virgil van Dijk", "pos": "DEF"}, {"name": "Ruben Dias", "pos": "DEF"}, {"name": "William Saliba", "pos": "DEF"}, {"name": "Antonio Rüdiger", "pos": "DEF"}, {"name": "John Stones", "pos": "DEF"},
        {"name": "Kyle Walker", "pos": "DEF"}, {"name": "Achraf Hakimi", "pos": "DEF"}, {"name": "Theo Hernandez", "pos": "DEF"}, {"name": "Federico Dimarco", "pos": "DEF"}, {"name": "Trent Alexander-Arnold", "pos": "DEF"},
        {"name": "Josko Gvardiol", "pos": "DEF"}, {"name": "Alejandro Grimaldo", "pos": "DEF"}, {"name": "Gabriel Magalhães", "pos": "DEF"}, {"name": "Ibrahima Konaté", "pos": "DEF"}, {"name": "Ronald Araújo", "pos": "DEF"},
        {"name": "Pau Cubarsí", "pos": "DEF"}, {"name": "Alessandro Bastoni", "pos": "DEF"}, {"name": "Benjamin Pavard", "pos": "DEF"}, {"name": "Dani Carvajal", "pos": "DEF"}, {"name": "Ferland Mendy", "pos": "DEF"},
        {"name": "Manuel Akanji", "pos": "DEF"}, {"name": "Nathan Aké", "pos": "DEF"}, {"name": "Matthijs de Ligt", "pos": "DEF"}, {"name": "Kim Min-jae", "pos": "DEF"}, {"name": "Lucas Digne", "pos": "DEF"},
        {"name": "Raphaël Varane", "pos": "DEF"}, {"name": "Thiago Silva", "pos": "DEF"}, {"name": "Marquinhos", "pos": "DEF"}, {"name": "Presnel Kimpembe", "pos": "DEF"}, {"name": "Lucas Hernández", "pos": "DEF"},
        {"name": "Dayot Upamecano", "pos": "DEF"}, {"name": "Jeremie Frimpong", "pos": "DEF"}, {"name": "Pervis Estupiñán", "pos": "DEF"}, {"name": "Reece James", "pos": "DEF"}, {"name": "Ben Chilwell", "pos": "DEF"},
        {"name": "Luke Shaw", "pos": "DEF"}, {"name": "Harry Maguire", "pos": "DEF"}, {"name": "Lisandro Martínez", "pos": "DEF"}, {"name": "Victor Lindelöf", "pos": "DEF"}, {"name": "Eric García", "pos": "DEF"},
        {"name": "Andreas Christensen", "pos": "DEF"}, {"name": "Jules Koundé", "pos": "DEF"}, {"name": "Inigo Martínez", "pos": "DEF"}, {"name": "César Azpilicueta", "pos": "DEF"}, {"name": "Stefan de Vrij", "pos": "DEF"},
        {"name": "Denzel Dumfries", "pos": "DEF"}, {"name": "Matteo Darmian", "pos": "DEF"}, {"name": "Francesco Acerbi", "pos": "DEF"}, {"name": "Gleison Bremer", "pos": "DEF"}, {"name": "Danilo", "pos": "DEF"},
        # MID (50)
        {"name": "Kevin De Bruyne", "pos": "MID"}, {"name": "Jude Bellingham", "pos": "MID"}, {"name": "Rodri", "pos": "MID"}, {"name": "Declan Rice", "pos": "MID"}, {"name": "Martin Ødegaard", "pos": "MID"},
        {"name": "Federico Valverde", "pos": "MID"}, {"name": "Toni Kroos", "pos": "MID"}, {"name": "Luka Modrić", "pos": "MID"}, {"name": "Bernardo Silva", "pos": "MID"}, {"name": "Bruno Fernandes", "pos": "MID"},
        {"name": "Florian Wirtz", "pos": "MID"}, {"name": "Jamal Musiala", "pos": "MID"}, {"name": "Pedri", "pos": "MID"}, {"name": "Gavi", "pos": "MID"}, {"name": "Frenkie de Jong", "pos": "MID"},
        {"name": "Alexis Mac Allister", "pos": "MID"}, {"name": "Enzo Fernández", "pos": "MID"}, {"name": "Moises Caicedo", "pos": "MID"}, {"name": "Eduardo Camavinga", "pos": "MID"}, {"name": "Aurélien Tchouaméni", "pos": "MID"},
        {"name": "Hakan Çalhanoğlu", "pos": "MID"}, {"name": "Nicolo Barella", "pos": "MID"}, {"name": "Joshua Kimmich", "pos": "MID"}, {"name": "Leon Goretzka", "pos": "MID"}, {"name": "Cole Palmer", "pos": "MID"},
        {"name": "Ilkay Gündoğan", "pos": "MID"}, {"name": "Casemiro", "pos": "MID"}, {"name": "Christian Eriksen", "pos": "MID"}, {"name": "Mason Mount", "pos": "MID"}, {"name": "James Maddison", "pos": "MID"},
        {"name": "Dominik Szoboszlai", "pos": "MID"}, {"name": "Conor Gallagher", "pos": "MID"}, {"name": "Thiago Alcântara", "pos": "MID"}, {"name": "Fabinho", "pos": "MID"}, {"name": "Jordan Henderson", "pos": "MID"},
        {"name": "N'Golo Kanté", "pos": "MID"}, {"name": "Paul Pogba", "pos": "MID"}, {"name": "Marco Verratti", "pos": "MID"}, {"name": "Georginio Wijnaldum", "pos": "MID"}, {"name": "Sergej Milinković-Savić", "pos": "MID"},
        {"name": "Piotr Zieliński", "pos": "MID"}, {"name": "Stanislav Lobotka", "pos": "MID"}, {"name": "Davide Frattesi", "pos": "MID"}, {"name": "Henrikh Mkhitaryan", "pos": "MID"}, {"name": "Teun Koopmeiners", "pos": "MID"},
        {"name": "Lucas Paquetá", "pos": "MID"}, {"name": "Bruno Guimarães", "pos": "MID"}, {"name": "Joëlinton", "pos": "MID"}, {"name": "Sandro Tonali", "pos": "MID"}, {"name": "Boubacar Kamara", "pos": "MID"},
        # ATK (60)
        {"name": "Kylian Mbappé", "pos": "ATK"}, {"name": "Erling Haaland", "pos": "ATK"}, {"name": "Lionel Messi", "pos": "ATK"}, {"name": "Cristiano Ronaldo", "pos": "ATK"}, {"name": "Vinícius Júnior", "pos": "ATK"},
        {"name": "Harry Kane", "pos": "ATK"}, {"name": "Mohamed Salah", "pos": "ATK"}, {"name": "Bukayo Saka", "pos": "ATK"}, {"name": "Phil Foden", "pos": "ATK"}, {"name": "Antoine Griezmann", "pos": "ATK"},
        {"name": "Lautaro Martínez", "pos": "ATK"}, {"name": "Son Heung-min", "pos": "ATK"}, {"name": "Rafael Leão", "pos": "ATK"}, {"name": "Victor Osimhen", "pos": "ATK"}, {"name": "Khvicha Kvaratskhelia", "pos": "ATK"},
        {"name": "Rodrygo", "pos": "ATK"}, {"name": "Gabriel Martinelli", "pos": "ATK"}, {"name": "Ollie Watkins", "pos": "ATK"}, {"name": "Alexander Isak", "pos": "ATK"}, {"name": "Darwin Núñez", "pos": "ATK"},
        {"name": "Julian Alvarez", "pos": "ATK"}, {"name": "Marcus Rashford", "pos": "ATK"}, {"name": "Jack Grealish", "pos": "ATK"}, {"name": "Dušan Vlahović", "pos": "ATK"}, {"name": "Romelu Lukaku", "pos": "ATK"},
        {"name": "Robert Lewandowski", "pos": "ATK"}, {"name": "Lamine Yamal", "pos": "ATK"}, {"name": "Endrick", "pos": "ATK"}, {"name": "Viktor Gyökeres", "pos": "ATK"}, {"name": "Benjamin Šeško", "pos": "ATK"},
        {"name": "Karim Benzema", "pos": "ATK"}, {"name": "Neymar Jr.", "pos": "ATK"}, {"name": "Sadio Mané", "pos": "ATK"}, {"name": "Roberto Firmino", "pos": "ATK"}, {"name": "Gabriel Jesus", "pos": "ATK"},
        {"name": "Richarlison", "pos": "ATK"}, {"name": "Richarlison", "pos": "ATK"}, {"name": "Alejandro Garnacho", "pos": "ATK"}, {"name": "Rasmus Højlund", "pos": "ATK"}, {"name": "Marcus Thuram", "pos": "ATK"},
        {"name": "Marko Arnautovic", "pos": "ATK"}, {"name": "Alexis Sánchez", "pos": "ATK"}, {"name": "Ángel Di María", "pos": "ATK"}, {"name": "Paulo Dybala", "pos": "ATK"}, {"name": "Federico Chiesa", "pos": "ATK"},
        {"name": "Domenico Berardi", "pos": "ATK"}, {"name": "Ciro Immobile", "pos": "ATK"}, {"name": "Gianluca Scamacca", "pos": "ATK"}, {"name": "Mateo Retegui", "pos": "ATK"}, {"name": "Giacomo Raspadori", "pos": "ATK"},
        {"name": "Olivier Giroud", "pos": "ATK"}, {"name": "Christian Pulisic", "pos": "ATK"}, {"name": "Noah Okafor", "pos": "ATK"}, {"name": "Tammy Abraham", "pos": "ATK"}, {"name": "Luka Jović", "pos": "ATK"},
        {"name": "Álvaro Morata", "pos": "ATK"}, {"name": "Ferran Torres", "pos": "ATK"}, {"name": "Ansu Fati", "pos": "ATK"}, {"name": "Raphinha", "pos": "ATK"}, {"name": "Joselu", "pos": "ATK"}
    ]
}
st.set_page_config(page_title="Draft Arena", layout="centered")

# --- ΚΛΕΙΔΩΜΑ ΧΡΗΣΤΗ ΣΤΗ ΣΥΣΚΕΥΗ ---
if 'my_name' not in st.session_state:
    st.session_state.my_name = None

game_started = get_db("game_started", False)

if not game_started:
    st.title("🏀 DRAFT LOBBY")
    players = get_db("lobby_players", [])
    
    # Επιλογή ονόματος - Μόνο αν δεν έχει επιλεγεί ήδη
    if st.session_state.my_name is None:
        name = st.text_input("Γράψε το όνομα σου:")
        cat = st.selectbox("Κατηγορία:", list(DATABASE.keys()))
        if st.button("➕ ΕΙΣΟΔΟΣ"):
            if name and name not in players:
                st.session_state.my_name = name
                players.append(name)
                set_db("lobby_players", players)
                set_db("selected_cat", cat)
                st.rerun()
    else:
        st.success(f"Είσαι ο: {st.session_state.my_name}")
        st.write("Περιμένουμε τον Host να πατήσει Έναρξη...")

    if len(players) >= 2 and st.button("🚀 ΕΝΑΡΞΗ ΠΑΙΧΝΙΔΙΟΥ"):
        set_db("game_started", True)
        set_db("friends", players)
        set_db("host", players[0])
        set_db("wallets", {f: 20 for f in players})
        set_db("rosters", {f: [] for f in players})
        pool = DATABASE[get_db("selected_cat")].copy()
        random.shuffle(pool)
        set_db("pool", pool)
        set_db("curr_p", None)
        st.rerun()
else:
    # --- ΠΑΙΧΝΙΔΙ ΣΕ ΕΞΕΛΙΞΗ ---
    friends = get_db("friends", [])
    host = get_db("host")
    wallets = get_db("wallets")
    rosters = get_db("rosters")
    curr_p = get_db("curr_p")
    curr_bid = get_db("curr_bid", 0)
    highest_bidder = get_db("highest_bidder", "Κανένας")
    
    my_name = st.session_state.my_name
    
    st.title("🔥 DRAFT FLOOR")
    st.write(f"👤 Εσύ: **{my_name}** | 💰: {wallets[my_name]}€")

    # Μόνο ο Host βλέπει τα κουμπιά ελέγχου
    if host == my_name:
        if curr_p is None:
            if st.button("🎯 ΒΓΑΛΕ ΠΑΙΚΤΗ"):
                pool = get_db("pool", [])
                if pool:
                    set_db("curr_p", pool.pop(0))
                    set_db("pool", pool)
                    st.rerun()
        else:
            if st.button("🔨 ΚΑΤΟΧΥΡΩΣΗ"):
                if highest_bidder != "Κανένας":
                    wallets[highest_bidder] -= curr_bid
                    rosters[highest_bidder].append(curr_p)
                    set_db("wallets", wallets)
                    set_db("rosters", rosters)
                pool = get_db("pool", [])
                if pool:
                    set_db("curr_p", pool.pop(0))
                    set_db("pool", pool)
                    set_db("curr_bid", 0)
                    set_db("highest_bidder", "Κανένας")
                else:
                    set_db("curr_p", None)
                st.rerun()

    # Εμφάνιση παίκτη και Bidding
    if curr_p:
        st.info(f"Σε δημοπρασία: {curr_p['name']} ({curr_p['pos']})")
        st.write(f"👑 Υψηλότερο bid: {curr_bid}€ από {highest_bidder}")
        
        # Το bidding γίνεται μόνο από τον χρήστη της συσκευής
        max_v = wallets[my_name]
        if max_v > curr_bid:
            bid = st.number_input("💵 Πόσα δίνεις;", min_value=curr_bid+1, max_value=max_v, value=curr_bid+1)
            if st.button("⚡ ΥΠΟΒΟΛΗ BID"):
                set_db("curr_bid", bid)
                set_db("highest_bidder", my_name)
                st.rerun()
        else:
            st.warning("⚠️ Δεν έχεις χρήματα για bid.")

    # Εμφάνιση ρόστερ όλων (Read-only για όλους)
    st.write("---")
    st.subheader("📊 Ομάδες:")
    for f in friends:
        r_list = ", ".join([p['name'] for p in rosters[f]])
        st.write(f"**{f}**: {r_list} (💰{wallets[f]}€)")
>>>>>>> ac7bf7aef42397cb022a631980677391735a33b7
