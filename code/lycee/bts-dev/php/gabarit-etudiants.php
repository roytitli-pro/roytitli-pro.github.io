<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TP PHP - Gestion des Étudiants</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f4f4f4;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        h1, h2 {
            color: #333;
        }
        form {
            margin-bottom: 30px;
        }
        label {
            display: block;
            margin-top: 10px;
            font-weight: bold;
        }
        input, select {
            width: 100%;
            padding: 8px;
            margin-top: 5px;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-sizing: border-box;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            margin-top: 15px;
        }
        button:hover {
            background-color: #0056b3;
        }
        .etudiant-card {
            background-color: #f9f9f9;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #007bff;
            border-radius: 4px;
        }
        .message {
            padding: 10px;
            margin: 10px 0;
            border-radius: 4px;
        }
        .success {
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        .error {
            background-color: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📚 TP PHP - Gestion des Étudiants BTS SIO</h1>

<?php
// Démarrer la session pour stocker les données
session_start();

// Initialiser le tableau des étudiants s'il n'existe pas
if (!isset($_SESSION['etudiants'])) {
    $_SESSION['etudiants'] = [];
}

// ========== ZONE DE CODE - À COMPLÉTER PAR LES ÉTUDIANTS ==========

// TODO: Créer la fonction ajouterEtudiant($nom, $prenom, $age, $classe)

// Cette fonction doit créer un tableau associatif avec les infos de l'étudiant
// et l'ajouter à $_SESSION['etudiants']


// TODO: Créer la fonction afficherEtudiants()
// Cette fonction doit afficher tous les étudiants dans des cards HTML


// TODO: Créer la fonction calculerAgeMoyen()
// Cette fonction doit retourner l'âge moyen de tous les étudiants


// TODO: Créer la fonction compterParClasse()
// Cette fonction doit retourner un tableau avec le nombre d'étudiants par classe


// TODO: Créer la fonction validerFormulaire($nom, $prenom, $age, $classe)
// Cette fonction doit vérifier que toutes les données sont correctes
// et retourner un tableau d'erreurs (vide si tout est OK)


// ========== TRAITEMENT DU FORMULAIRE ==========

$message = "";

// TODO: Compléter le traitement du formulaire
// Vérifier si le formulaire a été soumis
// Récupérer les données POST
// Valider les données avec votre fonction
// Si OK: ajouter l'étudiant et afficher un message de succès
// Sinon: afficher les erreurs


?>

        <!-- FORMULAIRE D'AJOUT -->
        <h2>➕ Ajouter un Étudiant</h2>
        <form method="POST" action="">
            
            <label for="nom">Nom :</label>
            <input type="text" id="nom" name="nom" required>
            
            <label for="prenom">Prénom :</label>
            <input type="text" id="prenom" name="prenom" required>
            
            <label for="age">Âge :</label>
            <input type="number" id="age" name="age" min="15" max="30" required>
            
            <label for="classe">Classe :</label>
            <select id="classe" name="classe" required>
                <option value="">-- Choisir --</option>
                <option value="BTS SIO SISR">BTS SIO SISR</option>
                <option value="BTS SIO SLAM">BTS SIO SLAM</option>
            </select>
            
            <button type="submit">Ajouter l'étudiant</button>
        </form>

        <hr>

        <!-- TODO: AFFICHAGE DES STATISTIQUES -->
        <!-- Utiliser vos fonctions pour afficher:
             - Le nombre total d'étudiants
             - L'âge moyen
             - La répartition par classe
        -->

        <hr>

        <!-- TODO: AFFICHAGE DES ÉTUDIANTS -->
        <!-- Appeler votre fonction afficherEtudiants() ici -->

    </div>
</body>
</html>