PRAGMA foreign_keys = ON;


CREATE TABLE IF NOT EXISTS Categorie (

    Id INTEGER primary key autoincrement,
    Categoria VARCHAR(300) NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS Spese(

    Id INTEGER primary key autoincrement,
    data_ DATE NOT NULL,
    Importo FLOAT NOT NULL,
    Id_Categoria  INTEGER NOT NULL,
    FOREIGN KEY (Id_Categoria) REFERENCES Categorie(Id)
);
CREATE TABLE IF NOT EXISTS Budget(

    Id INTEGER primary key autoincrement,
    Mese CHAR CHECK(Mese IN ('01','02','03','04','05','06','07','08','09','10','11','12')),
    Anno CHAR(4),
    Spendibile FLOAT NOT NULL,
    Id_Categoria INTEGER NOT NULL, 
    FOREIGN KEY (Id_Categoria) REFERENCES Categorie(Id),
    UNIQUE (Mese, Anno, Id_Categoria)
);
CREATE TABLE IF NOT EXISTS Stato_App (
    stato VARCHAR(50) PRIMARY KEY,
    valore INTEGER NOT NULL
);

