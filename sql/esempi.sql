
INSERT INTO Categorie (Categoria) VALUES
('Alimentari'),
('Trasporti'),
('Generiche');

INSERT INTO Spese ('data_','Importo','Id_Categoria') VALUES
('2026-01-01', 50.00, 1),
('2026-03-02', 20.00, 2),
('2026-02-03', 30.00, 3);

INSERT INTO Budget ('Mese','Anno','Spendibile','Id_Categoria') VALUES
('01', 2026, 100.00, 1),
('03', 2026, 50.00, 2),
('02', 2026, 375.00, 3);
