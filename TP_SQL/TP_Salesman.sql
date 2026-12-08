/*
1. Écrivez une requête SQL pour trouver les détails des vendeurs originaires de la ville « Paris »
ou de la ville « Rome ». Renvoyez salesman_id, nom, ville, commission
*/
SELECT salesman_id, nom, ville, commission
FROM client
WHERE ville = "Paris" OR ville = "Rome"

/*
2. Écrivez une requête SQL pour sélectionner les commandes comprises entre 500 et 4 000 (les valeurs de début et de fin sont incluses).
Exclure les commandes pour les montants 948,50 et 1983,43. Renvoyez ord_no, purch_amt, ord_date, customer_id et salesman_id.
*/
SELECT ord_no, purch_amt, ord_date, customer_id et salesman_id
FROM orders
WHERE (purch_amt BETWEEN 500 AND 4000) AND purch_amt != 948,50 AND purch_amt != 1983,43

/*
3. Écrivez une requête SQL pour localiser les vendeurs qui ne vivent pas dans la même ville que
celle de leurs clients et qui ont reçu une commission de plus de 12 % de la part de l'entreprise.
Nom du client de retour, ville du client, vendeur, ville du vendeur, commission.
*/
SELECT c.cust_name, c.city, s.name, s.city, s.commission
FROM customer AS c
JOIN salesman AS s ON c.salesman_id = s.salesman_id
WHERE c.city != s.city AND s.commission > 0.12;

/*
4. Écrivez une requête SQL pour trouver les détails d'une
commande. Renvoyez ord_no, ord_date, purch_amt, nom du
client, grade, vendeur, commission.
*/
SELECT o.ord_no, o.ord_date, o.purch_amt, c.cust_name, c.grade, s.name, s.commission
FROM orders AS o
JOIN salesman AS s ON salesman_id
JOIN customer AS c ON customer_id

/*
5. Écrivez une instruction SQL pour joindre les tables
salesman, customer et orders afin que la même colonne de
chaque table apparaisse une fois et que seules les lignes
relationnelles soient renvoyées
*/
SELECT *
FROM orders
INNER JOIN customer
INNER JOIN salesman

/*
6. Écrivez une instruction SQL pour créer un rapport avec le
nom du client, la ville, le numéro de commande, la date de la
commande et le montant de la commande par ordre croissant en
fonction de la date de la commande afin de déterminer si l'un
des clients existants a passé une commande ou non
*/
SELECT c.cust_name, c.city, o.ord_no, o.ord_date, o.purch_amt
FROM customer AS c
LEFT JOIN orders AS o ON c.customer_id = o.customer_id
ORDER BY o.ord_date

