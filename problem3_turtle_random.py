import turtle
import random

def dessiner_carre(t, taille):
    for _ in range(4):
        t.forward(taille)
        t.left(90)

def dessiner_triangle(t, taille):
    for _ in range(3):
        t.forward(taille)
        t.left(120)

def dessiner_cercle(t, taille):
    t.circle(taille / 2)

def main():
    
    s = turtle.Screen()
    t = turtle.Turtle()
    t.speed(0) 
    
    try:
        n = int(input("Entrez un nombre entier N (entre 0 et 9) : "))
    except ValueError:
        print("Veuillez entrer un chiffre valide.")
        return

    formes = [dessiner_carre, dessiner_triangle, dessiner_cercle]
    couleurs = ["red", "blue", "green", "yellow", "purple", "orange"]

    for _ in range(n):
        
        taille = random.randint(20, 100) 
        couleur = random.choice(couleurs)
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        forme_choisie = random.choice(formes)
        
        
        t.penup()
        t.goto(x, y)
        t.pendown()
        
        
        t.color(couleur)
        t.begin_fill()
        forme_choisie(t, taille)
        t.end_fill()

    print("Dessin terminé. Cliquez sur la fenêtre pour fermer.")
    s.exitonclick()

if __name__ == "__main__":
    main()