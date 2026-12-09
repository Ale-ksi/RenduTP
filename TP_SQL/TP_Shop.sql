--1. Obtenir l’utilisateur ayant le prénom “Muriel” et le mot de passe “test11”, sachant que l’encodage du mot de passe est effectué avec l’algorithme Sha1.--
SELECT *
FROM client
WHERE prenom = 'Muriel'
AND password = SHA1('test11')

--2. Obtenir la liste de tous les produits qui sont présent sur plusieurs commandes.
SELECT nom
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1

--3. Obtenir la liste de tous les produits qui sont présent sur plusieurs commandes et y ajouter une colonne qui liste les identifiants des commandes associées.
SELECT nom, COUNT(DISTINCT commande_id) AS nb_commandes, GROUP_CONCAT(DISTINCT commande_id) AS commandes
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1

--4. Enregistrer le prix total à l’intérieur de chaque ligne des commandes, en fonction du prix unitaire et de la quantité
UPDATE commande_ligne
SET prix_total = prix_unitaire * quantite

--5. Obtenir le montant total pour chaque commande et y voir facilement la date associée à cette commande ainsi que le prénom et nom du client associé
SELECT c.id, c.date_achat, cl.prenom, cl.nom, SUM(l.prix_total) AS total
FROM commande AS c
JOIN client AS cl ON c.client_id = cl.id
JOIN commande_ligne AS l ON c.id = l.commande_id
GROUP BY c.id, c.date_achat, cl.prenom, cl.nom

--6. Enregistrer le montant total de chaque commande dans le champ intitulé “cache_prix_total”
UPDATE commande AS c
SET cache_prix_total = ( SELECT SUM(l.prix_total) FROM commande_ligne AS l WHERE l.commande_id = c.id)

--7. Obtenir le montant global de toutes les commandes, pour chaque mois
SELECT MONTH(date_achat) AS mois, SUM(cache_prix_total) AS total
FROM commande
GROUP BY  MONTH(date_achat)
ORDER BY annee, mois

--8. Obtenir la liste des 10 clients qui ont effectué le plus grand montant de commandes, et obtenir ce montant total pour chaque client.
SELECT cl.id, cl.prenom, cl.nom, SUM(c.cache_prix_total) AS total
FROM client AS cl
JOIN commande AS c ON cl.id = c.client_id
GROUP BY cl.id, cl.prenom, cl.nom
ORDER BY total DESC
LIMIT 10

--9. Obtenir le montant total des commandes pour chaque date
SELECT date_achat, SUM(cache_prix_total) AS total
FROM commande
ORDER BY date_achat;

--10. Ajouter une colonne intitulée “category” à la table contenant les commandes. Cette colonne contiendra une valeur numérique
ALTER TABLE commande
ADD category INT


/*11. Enregistrer la valeur de la catégorie, en suivant les règles suivantes :
    - “1” pour les commandes de moins de 200€
    - “2” pour les commandes entre 200€ et 500€
    - “3” pour les commandes entre 500€ et 1.000€
    - “4” pour les commandes supérieures à 1.000€*/
UPDATE commande
SET category = CASE
    WHEN cache_prix_total < 200 THEN 1
    WHEN cache_prix_total < 500 THEN 2
    WHEN cache_prix_total < 1000 THEN 3
    ELSE 4
END 

--12. Créer une table intitulée “commande_category” qui contiendra le descriptif de ces catégories
CREATE TABLE commande_category (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    descriptif VARCHAR(255) NOT NULL,
    PRIMARY KEY (id)
);

--13. Insérer les 4 descriptifs de chaque catégorie au sein de la table précédemment créée
INSERT INTO commande_category (id, descriptif)
VALUES
(1, 'Commande inférieure à 200 euros'),
(2, 'Commande entre 200 et 500 euros'),
(3, 'Commande entre 500 et 1000 euros'),
(4, 'Commande supérieure à 1000 euros');

14. Supprimer toutes les commandes (et les lignes des commandes) inférieur au 1er février 2019. Cela doit être effectué en 2 requêtes maximum
