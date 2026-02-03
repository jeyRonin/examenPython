# problem3_turtle_random.py

import turtle
import random

t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)


def carre(taille):
    for i in range(4):
        t.forward(taille)
        t.right(90)


def triangle(taille):
    for i in range(3):
        t.forward(taille)
        t.right(120)


def cercle(taille):
    t.circle(taille)


N = int(input("Entrez un nombre N (0 à 9) : "))

formes = ["carre", "triangle", "cercle"]

for i in range(N):

    t.penup()
    x = random.randint(-300, 300)
    y = random.randint(-300, 300)
    t.goto(x, y)
    t.pendown()

    couleur = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
    t.color(couleur)

    taille = random.randint(20, 100)

    choix = random.choice(formes)

    if choix == "carre":
        carre(taille)
    elif choix == "triangle":
        triangle(taille)
    else:
        cercle(taille)

turtle.done()
