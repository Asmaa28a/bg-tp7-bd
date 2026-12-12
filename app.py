#les exercices 12, 13, 14 et 15 dans une seule application
# Installation : pip install flask-mysql dans le slide 95 

# On importe Flask et le module flask_mysql dans le slide 98 
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

# Module json pour la page /dataJson
import json

#serveur Web dans le slide 97
app = Flask(__name__)

# le connecteur Flask_MySQL dans slide 99 
mysql = MySQL()

# Configuration du connecteur dans les slides 101-102 
app.config['MYSQL_DATABASE_HOST']     = 'localhost'
app.config['MYSQL_DATABASE_PORT']     = 3306
app.config['MYSQL_DATABASE_USER']     = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = '5734a'
app.config['MYSQL_DATABASE_DB']       = 'db_persons'


#  initialise le connecteur avec notre application le slide 100 
mysql.init_app(app)


# Fonction qui lit toutes les personnes de la table person dans slide 103 
def getPersons():
    # Se connecter a la base de donnees
    conn = mysql.connect()
    # On cree un curseur
    cursor = conn.cursor()
    # On execute une requete SQL de lecture
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    # On lit le resultat (des tuples)
    data = cursor.fetchall()
    # On ferme le curseur
    cursor.close()
    return data

#--------------------------------------------------------

# Route / : page d'accueil avec le tableau des personnes 
@app.route('/')
def index():
    data = getPersons()
    total = 0
    for d in data:
        total = total + d[3]
    # On envoie les donnees a la template dans le slide 104 
    return render_template('index.html', data=data, total=total)


# Route /formAdd : formulaire d'ajout 
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

#--------------------------------------------------------

# Route /addPerson : insertion d'une personne exo12
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    
    # Recuperation des donnees
    nom    = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connexion + curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # On recupere le max id pour calculer le nouvel id 
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    
    # Si la table est vide, max(id) retourne None
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Requete INSERT
    cursor.execute("INSERT INTO person "
                   "VALUES(" + str(new_ID) + ', "' + nom + '", "' + prenom + '", ' + points + ')')
    
    # On confirme notre requete
    conn.commit()
    cursor.close()

    # On revient a l'accueil 
    return redirect('/')


#----------------------------------------------------------------------------------------

# Route /formUpdate : formulaire de maj Exo 13
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Route /updatePerson : modification d'une pers
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    
    id     = request.form["valId"]
    nom    = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requete UPDATE
    cursor.execute("UPDATE person set "
                   'nom="' + nom + '", '
                   'prenom="' + prenom + '", '
                   'points=' + points + ' '
                   'WHERE id=' + id)
    
    # On confirme notre requete
    conn.commit()
    cursor.close()

   
    return redirect('/')


#----------------------------------------------------------------------------------------

# Route /formDelete  suppression Exo 14
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Route /deletePerson : suppression d'une pers Exo 14,
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    
    # Recuperation de l'id saisi
    id = request.form["valId"]

    conn = mysql.connect()
    cursor = conn.cursor()
    
    # Requete DELETE
    cursor.execute("DELETE FROM person WHERE id=" + id)
    
    # On confirme notre requete
    conn.commit()
    cursor.close()

    # On revient a l'accueil 
    return redirect('/')


# Route /dataJson : affiche les personnes au format JSON (bouton Console)
@app.route('/dataJson')
def dataJson():
    
    data = getPersons()
    # On transforme chaque tuple en dictionnaire
    persons = []
    for d in data:
        persons.append({"id": d[0], "nom": d[1], "prenom": d[2], "points": d[3]})
        
    # On transforme la liste en texte JSON
    texte = json.dumps(persons, indent=4)
    return render_template('dataJson.html', texte=texte)


# Le serveur ecoute
if __name__ == '__main__':
    app.run(debug=True)
