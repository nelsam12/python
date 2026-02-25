concert = {
    "nom": "",
    "date": "",
    "lieu": "",
    "nombre_places" : 0,
    "places_restants" : 0,
    "prix" : 0,
    "billets" : [
        {
            "identifiant" : "",
            "nom_concert" : "",
            "nom_spectateur" : "",
            "date" : "",
            "prix" : "",
            "qr_code" : ""
        }
    ]
}


# nom = input ("Nom du concert ?")
# date = input("Date du concert ?")
# lieu = input ("Lieu du concert ?")
# nombre_places =  input("Nombre de place ?") # 10
# places_restantes = nombre_places # 10 
# prix =  input("Prix du concert")


import datetime
def get_valide_date(ma_date = "") -> str:
    while True:
        date = input("Date du concert ? (format: YYYY/MM/DD) ")
        try:
            datetime.datetime.strptime(date, "%Y/%m/%d")
            return date
        except ValueError:
            print("Format de date invalide (Bon format: YYYY/MM/DD). Veuillez réessayer.")

# Passer le format en paramètre
# "YYYY/MM/DD"  ==> "%Y/%m/%d"
# "DD/MM/YYYY" ==> "%d/%m/%Y"
# "MM/DD/YYYY" ==> "%m/%d/%Y"
# "YYYY-MM-DD" ==> "%Y-%m-%d"
# replace 
# boucle while
# condition
# Signature : def get_valide_date(ma_date = "", format = "%Y/%m/%d") -> str:


# Menu
def afficher_menu():
    print("1. Ajouter un concert")
    print("2. Afficher les concerts")
    print("0. Quitter")

afficher_menu()
