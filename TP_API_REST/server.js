const express = require('express');
const mysql = require('mysql2');
const app = express();
const PORT = 3000;

app.use(express.json());
app.use(express.static('public'));

// connexion à MySQL
const db = mysql.createConnection({
    host: 'localhost',
    user: 'root',
    password: '',
    database: 'pkmdb',
    allowPublicKeyRetrieval: true
});

db.connect(err => {
    if (err) {
        console.error('Erreur :', err);
        return;
    }
    console.log('Connecté !');
});

// READ all
app.get('/api/pokemons', (req, res) => {
    db.query('SELECT * FROM pokemons', (err, results) => {
        if (err) return res.status(500).json(err);
        res.json(results);
    });
});

// READ un seul Pokémon
app.get('/api/pokemons/:id', (req, res) => {
    const id = req.params.id;
    db.query('SELECT * FROM pokemons WHERE id = ?', [id], (err, results) => {
        res.json(results);
    });
});

// Ajouter
app.post('/api/pokemons', (req, res) => {

    const nom = req.body.nom;
    const type = req.body.type;
    const niveau = req.body.niveau;
    const pv = req.body.pv;
    const attaque = req.body.attaque;

    const sql = "INSERT INTO pokemons (nom, type, niveau, pv, attaque) VALUES (?, ?, ?, ?, ?)";

    db.query(sql, [nom, type, niveau, pv, attaque]);
    console.log(nom, " de niveau ", niveau, " a été capturé !");
    res.json({ message: `${nom} de niveau ${niveau} a été capturé !` });
});

// Modifier
app.put('/api/pokemons/:id', (req, res) => {

    const nom = req.body.nom;
    const type = req.body.type;
    const niveau = req.body.niveau;
    const pv = req.body.pv;
    const attaque = req.body.attaque;

    const sql = 'UPDATE pokemons SET nom = ?, type = ?, niveau = ?, pv = ?, attaque = ? WHERE id = ?';

    db.query(sql, [nom, type, niveau, pv, attaque, req.params.id]);
    res.json({ message: `Le Pokémon ${id} a été transféré !` });

});

// Supprimer
app.delete('/api/pokemons/:id', (req, res) => {

    const id = req.params.id;
    const sql = 'DELETE FROM pokemons WHERE id = ?';

    db.query(sql, [id], () => {
        res.json({ message: `Le Pokémon ${id} a été transféré !` });
    });
});

app.listen(PORT, () => {
    console.log(`Serveur lancé sur http://localhost:${PORT}`);
});