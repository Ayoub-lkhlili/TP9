from models import Produit, Client
import sqlite_dao as sqlite
#import mysql_dao as mysql  # décommenter pour tester MySQL

def menu():
    print("\n=== Boutique CLI ===")
    print("1. Ajouter produit")
    print("2. Lister produits")
    print("3. Ajouter client")
    print("4. Lister clients")
    print("5. Rechercher client par email")
    print("6. Modifier prix produit")
    print("0. Quitter")
    return input("Choix : ")

def main():
    # Initialiser la base
    sqlite.init_db()
    # mysql.init_db()  # décommenter pour MySQL

    while True:
        choix = menu()
        if choix == "1":
            id = int(input("ID produit: "))
            nom = input("Nom produit: ")
            prix = float(input("Prix: "))
            sqlite.ajouter_produit(Produit(id, nom, prix))
        elif choix == "2":
            for p in sqlite.lister_produits():
                print(p)
        elif choix == "3":
            id = int(input("ID client: "))
            nom = input("Nom client: ")
            email = input("Email client: ")
            sqlite.ajouter_client(Client(id, nom, email))
        elif choix == "4":
            for c in sqlite.lister_clients():
                print(c)
        elif choix == "5":
            email = input("Email à rechercher: ")
            client = sqlite.rechercher_client_par_email(email)
            print(client if client else "Client non trouvé")
        elif choix == "6":
            id = int(input("ID produit: "))
            nouveau_prix = float(input("Nouveau prix: "))
            sqlite.modifier_prix_produit(id, nouveau_prix)
        elif choix == "0":
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
