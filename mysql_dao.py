import mysql.connector
from models import Produit, Client

MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # à adapter
    "database": "boutique"
}

def get_conn():
    return mysql.connector.connect(**MYSQL_CONFIG)


def init_db():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produit (
            id INT PRIMARY KEY,
            nom VARCHAR(255) NOT NULL,
            prix FLOAT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS client (
            id INT PRIMARY KEY,
            nom VARCHAR(255) NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


def ajouter_produit(produit: Produit):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produit (id, nom, prix) VALUES (%s, %s, %s)",
                   (produit.id, produit.nom, produit.prix))
    conn.commit()
    cursor.close()
    conn.close()


def lister_produits():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prix FROM produit")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [Produit(*row) for row in rows]


def ajouter_client(client: Client):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO client (id, nom, email) VALUES (%s, %s, %s)",
                   (client.id, client.nom, client.email))
    conn.commit()
    cursor.close()
    conn.close()


def lister_clients():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, email FROM client")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [Client(*row) for row in rows]


def rechercher_client_par_email(email):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, email FROM client WHERE email = %s", (email,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return Client(*row) if row else None


def modifier_prix_produit(id_produit, nouveau_prix):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("UPDATE produit SET prix = %s WHERE id = %s", (nouveau_prix, id_produit))
    conn.commit()
    cursor.close()
    conn.close()
