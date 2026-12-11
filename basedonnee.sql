CREATE DATABASE IF NOT EXISTS pkmdb;
USE pkmdb;

CREATE TABLE pokemons (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    type VARCHAR(30) NOT NULL,
    niveau INT DEFAULT 1,
    pv INT DEFAULT 20,
    attaque VARCHAR(50) NOT NULL
);

INSERT INTO pokemons (nom, type, niveau, pv, attaque) VALUES 
('Pikachu', 'Électrik', 25, 60, 'Tonnerre'),
('Salamèche', 'Feu', 12, 39, 'Flammèche'),
('Carapuce', 'Eau', 14, 44, 'Pistolet à O'),
('Bulbizarre', 'Plante', 10, 45, 'Fouet Lianes');
CREATE DATABASE IF NOT EXISTS pkmdb;
USE pkmdb;

CREATE TABLE pokemons (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    type VARCHAR(30) NOT NULL,
    niveau INT DEFAULT 1,
    pv INT DEFAULT 20,
    attaque VARCHAR(50) NOT NULL
);

INSERT INTO pokemons (nom, type, niveau, pv, attaque) VALUES 
('Pikachu', 'Électrik', 25, 60, 'Tonnerre'),
('Salamèche', 'Feu', 12, 39, 'Flammèche'),
('Carapuce', 'Eau', 14, 44, 'Pistolet à O'),
('Bulbizarre', 'Plante', 10, 45, 'Fouet Lianes');
