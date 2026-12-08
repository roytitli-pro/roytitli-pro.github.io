-- Schéma seul de la base « cinéma » (12 tables).
-- Extrait de cinema.sql : les INSERT de données ont été retirés pour rendre
-- le modèle lisible. Le fichier complet reste disponible à côté.

CREATE TABLE `abonnement` ( `id` int(11) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, `resum` varchar(255) DEFAULT NULL, `prix` int(11) DEFAULT NULL, `duree_abo` int(11) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `distrib` ( `id` int(11) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, `telephone` varchar(255) DEFAULT NULL, `adresse` varchar(255) DEFAULT NULL, `cpostal` varchar(255) DEFAULT NULL, `ville` varchar(255) DEFAULT NULL, `pays` varchar(255) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `fiche_personne` ( `id` int(11) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, `prenom` varchar(255) DEFAULT NULL, `date_naissance` datetime DEFAULT NULL, `email` varchar(255) DEFAULT NULL, `adresse` varchar(255) DEFAULT NULL, `cpostal` varchar(255) DEFAULT NULL, `ville` varchar(255) DEFAULT NULL, `pays` varchar(255) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `film` ( `id` int(11) NOT NULL DEFAULT '0', `genre_id` tinyint(4) DEFAULT NULL, `distrib_id` int(11) DEFAULT NULL, `titre` varchar(255) DEFAULT NULL, `resum` varchar(255) DEFAULT NULL, `date_debut_affiche` date DEFAULT NULL, `date_fin_affiche` date DEFAULT NULL, `duree_min` int(11) DEFAULT NULL, `annee_prod` int(11) DEFAULT NULL, PRIMARY KEY (`id`), KEY `id_genre` (`genre_id`), KEY `id_distrib` (`distrib_id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `genre` ( `id` tinyint(4) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `grille_programme` ( `film_id` int(11) DEFAULT NULL, `salle_id` int(11) DEFAULT NULL, `fiche_perso_ouvreur_id` int(11) DEFAULT NULL, `fiche_perso_technicien_id` int(11) DEFAULT NULL, `fiche_perso_menage_id` int(11) DEFAULT NULL, `debut_sceance` datetime DEFAULT NULL, `fin_sceance` datetime DEFAULT NULL ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `historique_membre` ( `membre_id` int(11) DEFAULT NULL, `film_id` int(11) DEFAULT NULL, `date` datetime DEFAULT NULL, KEY `id_membre` (`membre_id`), KEY `id_film` (`film_id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `job` ( `id` int(11) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, `salaire` varchar(255) DEFAULT NULL, `cadre` tinyint(1) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `membre` ( `id` int(11) NOT NULL DEFAULT '0', `fiche_perso_id` int(11) DEFAULT NULL, `abo_id` int(11) DEFAULT NULL, `date_abo` datetime DEFAULT NULL, `dernier_film_id` int(11) DEFAULT NULL, `date_dernier_film` datetime DEFAULT NULL, `date_inscription` datetime DEFAULT NULL, PRIMARY KEY (`id`), KEY `id_abo` (`abo_id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `personnel` ( `id` int(11) NOT NULL DEFAULT '0', `fiche_perso_id` int(11) DEFAULT NULL, `job_id` tinyint(4) DEFAULT NULL, `horraire` enum('','pm','am') DEFAULT NULL, `date_recrutement` datetime DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `reduction` ( `id` int(11) NOT NULL DEFAULT '0', `nom` varchar(255) DEFAULT NULL, `pourcentage_reduc` int(11) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;

CREATE TABLE `salle` ( `id` int(11) NOT NULL DEFAULT '0', `numero_salle` tinyint(4) DEFAULT NULL, `nom_salle` varchar(255) DEFAULT NULL, `etage_salle` int(11) DEFAULT NULL, `nbr_siege` int(11) DEFAULT NULL, PRIMARY KEY (`id`) ) ENGINE=MyISAM DEFAULT CHARSET=latin1;