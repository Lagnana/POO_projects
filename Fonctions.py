#!/usr/bin/python3

#-------------------------------------------------------------------------------------------------------------------#
                                        #---FONCTIONS---#
#-------------------------------------------------------------------------------------------------------------------#


# Importation de module
from Donnees import *
import os
import pickle
from random import choice


#-----------------------------------------------------------------#
# GESTION DE SCORES

def load_score():

    """ Cette fonction permet de recuperer les scores si et seulement si si le fichiers des scores existe et elle retourne un dictionnaire dans tous les cas: Si tel est le cas , on depickle. Sinon, on retourne un dictionnaire vide """
    if os.path.exists("Scores.txt"):
        with open("Scores.txt", "rb") as Le_Pendu:
            le_depickle = pickle.Unpickler(Le_Pendu)
            scores = le_depickle.load()
    else:
        #print("C'est ta premiere fois, Bienvenu!")
        scores = {}

    return scores
    

def dump_score(scores):
    
    """ Cette fonction permet d'enregistrer les scores dans le fichier """
    with open("Scores.txt", "wb") as Le_Pendu:
        le_pickle = pickle.Pickler(Le_Pendu)
        le_pickle.dump(scores)
    


# GESTION D'UTILISATEUR
def recuper_name_user():
    """ Cette fonction permet de recuperer le nom de l'utilisateur qui est compose d'au moins 4 caracteres, chiffres et lettres exclusivement.
    _Si tel n'est pas le cas , on appelle recursivement la fonction
    _Sinon on retourne le nom """
    user_name = input("Veillez saisir votre nom: ")
    user_name = user_name.capitalize()
    if len(user_name)<4 or not user_name.isalnum():
        print("Ce nom n'est pas valide")
        return recuper_name_user()

    else:
        #print("Votre nom est {0}".format(user_name))
        return user_name

# GESTION DE LETTRES SAISIES
def recuper_lettres():
    """ Cette fonction permet de recuperer la lettre saisie par l'utilisateur.
    _Si la chaine recuperee n'est pas une lettre, on appelle recursivement la fonction
    _Sinon on recupre la lettre"""
    lettre = input("Veillez saisie une lettre: ")
    lettre = lettre.lower()
    if len(lettre)>1 or not lettre.isalpha():
        print("Vous n'avez pas saisi une lettre")
        return recuper_lettres
    else:
        #print("Bien saisi!")
        return lettre


# GESTION DE MOT
def recuper_mot():
    """ Cette fonction permet de choisi un mot dans la liste de mot """
    return choice(listes)

def recuper_mot_masque(mot_complet, lettres_trouves):
    """ Cette fonction permet de masquer le mot choisi """
    mot_masque = ""
    for lettre in mot_complet:
        if lettre in lettres_trouves:
            mot_masque += lettre
        else :
            mot_masque += "*"
    return mot_masque


