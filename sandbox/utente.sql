CREATE TABLE utente (
  nome VARCHAR(255) NOT NULL,
  cognome VARCHAR(255) NOT NULL,
  codice_fiscale VARCHAR(16) NOT NULL PRIMARY KEY,
  data_di_nascita DATE NOT NULL
);
