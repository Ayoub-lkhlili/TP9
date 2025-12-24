import sqlite3
from models import Produit, Client

DB_PATH = "boutique.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INTEGER PRIMARY KEY,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INTEGER PRIMARY KEY,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        conn.commit()


def ajouter_produit(produit: Produit):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produit (id, nom, prix) VALUES (?, ?, ?)",
                       (produit.id, produit.nom, produit.prix))
        conn.commit()


def lister_produits():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, prix FROM produit")
        rows = cursor.fetchall()
        return [Produit(*row) for row in rows]


def ajouter_client(client: Client):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO client (id, nom, email) VALUES (?, ?, ?)",
                       (client.id, client.nom, client.email))
        conn.commit()


def lister_clients():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, email FROM client")
        rows = cursor.fetchall()
        return [Client(*row) for row in rows]


def rechercher_client_par_email(email):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, email FROM client WHERE email = ?", (email,))
        row = cursor.fetchone()
        return Client(*row) if row else None


def modifier_prix_produit(id_produit, nouveau_prix):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE produit SET prix = ? WHERE id = ?", (nouveau_prix, id_produit))
        conn.commit()
