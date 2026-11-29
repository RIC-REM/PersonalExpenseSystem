import sqlite3
import pathlib
import datetime

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
db = BASE_DIR / "sql/database.db" 
conn = sqlite3.connect(db)

script_crazione = BASE_DIR / "sql/database.sql"
esegui_script = script_crazione.read_text()
conn.executescript(esegui_script)
conn.commit()
stato_app = conn.execute("SELECT * FROM Stato_App").fetchone()
if stato_app is None:
    conn.execute("INSERT INTO Stato_App (stato, valore) VALUES ('esempio_inserito', 0)")
    conn.commit()
def controllo_categorie(conn):
    catergorie_presenti = conn.execute("SELECT Categoria FROM Categorie").fetchall()
    print("Categorie già presenti:")
    for categoria in catergorie_presenti:
        print(f" - {categoria[0]}")

def input_nuova_categoria(conn):
    while True:
        nome_categoria = input("Immettere il nome della categoria: ").strip()
        if not nome_categoria:
            print("Inserire un nome valido")
            continue
        else:
            break
    controllo_esistenza = conn.execute(f"SELECT Categoria FROM Categorie WHERE Categoria = '{nome_categoria}'").fetchone()
    if controllo_esistenza is None:
        conn.execute(f"INSERT INTO Categorie (Categoria) VALUES ('{nome_categoria}')")
        conn.commit()
        print("Categoria aggiunta con successo")
    else:
        print("Categoria già esistente")

def aggiungi_budget(conn):
    while True:
        mese_buget = input("Immettere il mese del budget (formato MM): ").strip()
        if mese_buget in ['01','02','03','04','05','06','07','08','09','10','11','12']:
            break
        else: print("Mese non valido. Inserire un valore tra 01 e 12.")
    anno_budget = input("Immettere l'anno del budget (formato YYYY): ")
    while True:
        spendibile_budget = input("Immettere la cifra spendibile: ").strip()

        if not spendibile_budget:
            print("Inserire un importo")
            continue

        try:
            importo = float(spendibile_budget.replace(",", "."))
        except ValueError:
            print("Importo non valido")
            continue

        if importo <= 0:
            print("L'importo deve essere maggiore di zero")
            continue

        break
    nome_categoria = input("Immettere il nome della categoria: ").strip()
    id_categoria = conn.execute(f"SELECT Id FROM Categorie WHERE Categoria = '{nome_categoria}'").fetchone()
    if id_categoria is not None:
        conn.execute(f"INSERT INTO Budget (Mese, Anno, Spendibile, Id_Categoria) VALUES ('{mese_buget}', '{anno_budget}', {importo}, {id_categoria[0]}) ON CONFLICT(Mese, Anno, Id_Categoria) DO UPDATE SET Spendibile = excluded.Spendibile")
        conn.commit()
    else : print("Categoria non esistente")

def modifica_budget(conn):
    while True:
        mese_buget = input("Immettere il mese del budget (formato MM): ").strip()
        if mese_buget in ['01','02','03','04','05','06','07','08','09','10','11','12']:
            break
        else: print("Mese non valido. Inserire un valore tra 01 e 12.")
    anno_budget = input("Immettere l'anno del budget (formato YYYY): ")
    while True:
        nuovo_budget = input("Immettere la cifra spendibile: ").strip()
        if not nuovo_budget:
            print("Inserire un importo")
            continue
        try:
            importo = float(nuovo_budget.replace(",", "."))
        except ValueError:
            print("Importo non valido")
            continue
        if importo <= 0:
            print("L'importo deve essere maggiore di zero")
            continue
        break
    nome_categoria = input("Immettere il nome della categoria: ").strip()
    id_categoria = conn.execute(f"SELECT Id FROM Categorie WHERE Categoria = '{nome_categoria}'").fetchone()
    if id_categoria is not None:
        conn.execute(f"UPDATE Budget SET Spendibile = {importo} WHERE Mese = '{mese_buget}' AND Anno = '{anno_budget}' AND Id_Categoria = {id_categoria[0]}")
        conn.commit()
    else : print("Categoria non esistente")


def controllo_budget(conn):
    while True:
        budget_mesile = input("immetere il mese da controllare oppure inserire 'anno' per vederli mese per mese: ").strip()
        if budget_mesile in ['01','02','03','04','05','06','07','08','09','10','11','12'] or budget_mesile == "anno":
            break
        print("Mese non valido. Inserire un valore tra 01 e 12 o 'anno'.")
    anno_controllo = input("Immettere l'anno da controllare (formato YYYY): ")
    if budget_mesile == "anno":
        buget_anno = conn.execute(f"SELECT b.Mese, b.Spendibile, c.Categoria FROM Budget b JOIN Categorie c ON b.Id_Categoria = c.Id WHERE b.Anno = '{anno_controllo}'").fetchall()
        for row in buget_anno:
            print(f"Mese: {row[0]}, Spendibile: {row[1]}, Categoria: {row[2]}")
    elif budget_mesile in ['01','02','03','04','05','06','07','08','09','10','11','12']:
        buget_mese = conn.execute(f"SELECT b.Mese, b.Spendibile, c.Categoria FROM Budget b JOIN Categorie c ON b.Id_Categoria = c.Id WHERE b.Mese = '{budget_mesile}' AND b.Anno = '{anno_controllo}'").fetchall()
        for row in buget_mese:
            print(f"Mese: {row[0]}, Spendibile: {row[1]}, Categoria: {row[2]}")
    else: print("Mese non valido")

def controllo_spese(conn):
    while True:
        mese_spese = input("Immettere mese da controllare (formato MM): ").strip()
        if mese_spese in ['01','02','03','04','05','06','07','08','09','10','11','12']:
            break
        print("Mese non valido. Inserire un valore tra 01 e 12.")
    anno_spese = input("Immettere anno da controllare (formato YYYY): ")
    query_spese = conn.execute(f"SELECT s.data_, s.Importo, c.Categoria FROM Spese as s JOIN Categorie as c on c.Id = s.Id_Categoria WHERE strftime('%m', s.data_) = '{mese_spese}' AND strftime('%Y', s.data_) = '{anno_spese}'").fetchall()
    controllo_spese = query_spese
    for row in controllo_spese:
        print(f"Data: {row[0]}, Importo: {row[1]}, Categoria: {row[2]}")
def aggiungi_spesa(conn):
    while True:
        data = input("Immettere la data della spesa: ").strip() 
        if data == None:
            print("Inserire una data(DD-MM-YYYY)")
            continue           
        try:
                datetime.datetime.strptime(data, "%d-%m-%Y")
                break
        except ValueError:
                print("Inserire una data con formato DD-MM-YYYY")
                continue
        
    while True:
        importo = input("Immettere l'importo della spesa(es 12392.00): ").strip()
        if not importo:
            print("Inserire un importo")
            continue
        try:
            float(importo.replace(",", "."))
        except ValueError:
            print("Importo non valido")
            continue
        if float(importo.replace(",", ".")) <= 0:
            print("L'importo deve essere maggiore di zero")
            continue
        break
    while True:
        categoria = input("Immettere la categoria della spesa: ").strip()
        if not categoria:
            print("Inserire una categoria")
            continue
        id_categoria = conn.execute(f"SELECT Id FROM Categorie WHERE Categoria = '{categoria}'").fetchone()
        if id_categoria is not None:
                data = datetime.datetime.strptime(data, "%d-%m-%Y").strftime("%Y-%m-%d")
                importo_query = float(importo.replace(",", "."))
                conn.execute(f"INSERT INTO Spese (data_, Importo, Id_Categoria) VALUES ('{data}', {importo_query}, {id_categoria[0]})")
                conn.commit()
                break
        else: print("Categoria non esistente") 
        continue
        
def status_budget(conn):
    while True:
        controllo_data = input("Immettere il mese da controllare oppure se tutto l'anno immettere 'anno':").strip()
        if controllo_data in ['01','02','03','04','05','06','07','08','09','10','11','12'] or controllo_data == "anno":
            break
        print("Mese non valido. Inserire un valore tra 01 e 12 o 'anno'.")
    anno_controllo = input("Immettere l'anno da controllare (formato YYYY): ")
    if controllo_data == "anno":
        query_anno = conn.execute(f"SELECT spese_cat.Totale_Categoria, b.Spendibile, c.Categoria, b.Mese, ROUND((spese_cat.Totale_Categoria / b.Spendibile) * 100, 0) as Percentuale_Speso FROM Budget as b JOIN Categorie as c on c.Id = b.Id_Categoria JOIN (SELECT Id_Categoria, strftime('%m', data_) as Mese_Spesa, SUM(Importo) as Totale_Categoria FROM Spese WHERE strftime('%Y', data_) = '{anno_controllo}' GROUP BY Id_Categoria, strftime('%m', data_)) as spese_cat on spese_cat.Id_Categoria = b.Id_Categoria AND spese_cat.Mese_Spesa = b.Mese WHERE b.Anno = '{anno_controllo}'")
        query_totale_anno = conn.execute(f"SELECT tot_spese.Totale_Speso, tot_budget.Totale_Spendibile, ROUND((tot_spese.Totale_Speso / tot_budget.Totale_Spendibile) * 100, 0) as Percentuale_Speso_Annua FROM (SELECT SUM(Importo) as Totale_Speso FROM Spese WHERE strftime('%Y', data_) = '{anno_controllo}') as tot_spese CROSS JOIN (SELECT SUM(Spendibile) as Totale_Spendibile FROM Budget WHERE Anno = '{anno_controllo}') as tot_budget")
        spese_anno = query_anno.fetchall()
        totale_anno = query_totale_anno.fetchone()
        for row in spese_anno:
            print(f"Mese: {row[3]}, Categoria: {row[2]}, Spesa: {row[0]}, Budget: {row[1]}, Percentuale spesa: {row[4]}%")  
        print(f"""Totale anno:
                  Spesa: {totale_anno[0]}, Budget: {totale_anno[1]}, Percentuale spesa: {totale_anno[2]}%""") 
    if controllo_data in ['01','02','03','04','05','06','07','08','09','10','11','12']:
        query_spese_mese = conn.execute(f"SELECT spese_cat.Totale_Categoria, b.Spendibile, c.Categoria, b.Mese, ROUND((spese_cat.Totale_Categoria / b.Spendibile) * 100, 0) as Percentuale_Speso FROM Budget as b JOIN Categorie as c on c.Id = b.Id_Categoria JOIN (SELECT Id_Categoria, SUM(Importo) as Totale_Categoria FROM Spese WHERE strftime('%m', data_) = '{controllo_data}' AND strftime('%Y', data_) = '{anno_controllo}' GROUP BY Id_Categoria) as spese_cat on spese_cat.Id_Categoria = b.Id_Categoria WHERE b.Mese = '{controllo_data}' AND b.Anno = '{anno_controllo}'")
        query_totale_mese = conn.execute(f"SELECT tot_spese.Totale_Speso, tot_budget.Totale_Spendibile, ROUND((tot_spese.Totale_Speso / tot_budget.Totale_Spendibile) * 100, 0) as Percentuale_Speso_Mese FROM (SELECT SUM(Importo) as Totale_Speso FROM Spese WHERE strftime('%m', data_) = '{controllo_data}' AND strftime('%Y', data_) = '{anno_controllo}') as tot_spese CROSS JOIN (SELECT SUM(Spendibile) as Totale_Spendibile FROM Budget WHERE Mese = '{controllo_data}' AND Anno = '{anno_controllo}') as tot_budget")
        spese_mese = query_spese_mese.fetchall()
        totale_mese = query_totale_mese.fetchone()
        for row in spese_mese:
            print(f"Mese: {row[3]}, Categoria: {row[2]}, Spesa: {row[0]}, Budget: {row[1]}, Percentuale spesa: {row[4]}%")  
        print(f"""Totale mese:
                  Spesa: {totale_mese[0]}, Budget: {totale_mese[1]}, Percentuale spesa: {totale_mese[2]}%""")




print("Benvenuto nel gestionale")


while True:
    print("1) Gestione Categorie")
    print("2) Gestione Budget Mensili")
    print("3) Gestione Spese")
    print("4) Controlla status budget")
    print("5) Inserisci esempio")    
    print("6) Chiudi")
    
    input_utente = input("Immettere il numero corrispondete alla scelta: ")

    if input_utente == "1":
        print("1) Aggiungi categoria")
        print("2) Controlla categorie")
        input_categorie = input("Immettere il numero corrispondete alla scelta: ")
        if input_categorie == "1":
            input_nuova_categoria(conn)
        elif input_categorie == "2":
            controllo_categorie(conn)
        else: print("Scelta non valida")
    elif input_utente == "2":
        print ("1) Aggiungi budget mensile")
        print ("2) Modifica budget mensile")
        print ("3) Controlla budget mensile")
        input_budget = input("Immettere il numero corrispondete alla scelta: ")
        if input_budget == "1":
            aggiungi_budget(conn)
        elif input_budget == "2":
            modifica_budget(conn)
        elif input_budget == "3":
            controllo_budget(conn)
        else: print("Scelta non valida")
    elif input_utente == "3":
        print("1) Aggiungi spesa")
        print("2) Controlla spese")
        input_spese = input("Immettere il numero corrispondete alla scelta: ")
        if input_spese == "1":
            aggiungi_spesa(conn)
        elif input_spese == "2":
            controllo_spese(conn)
        else: print("Scelta non valida")
    elif input_utente == "4":
        status_budget(conn)
    elif input_utente == "5":
        if stato_app is not None and stato_app[1] == 1:
            print("Esempio già inserito")
        else:
            esempio = BASE_DIR / "sql/esempi.sql"
            esegui_esempio = esempio.read_text()
            conn.executescript(esegui_esempio)
            conn.execute("UPDATE Stato_App SET valore = 1 WHERE stato = 'esempio_inserito'")
            conn.commit()
    elif input_utente == "6":
        print("Chiusura del gestionale")
        break
    else: print("Scelta non valida")