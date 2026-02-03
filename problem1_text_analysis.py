def analyser_texte():
    phrase = input("entrer une phrase:")
    phrase_min = phrase.lower()
    mot= phrase_min.split()

    nb_mots= len( mot)
    mot_plus_long = max (mot, key=len) if mot else ""
    voyelles = "aeiouy"
    nb_voyelles = sum (1 for char in phrase_min if char in voyelles)

    noveaux_mots = []
    for mot in mot :
        if len(mot) % 2 == 0 :
            noveaux_mots.append (mot.upper())
        else :
            noveaux_mots.append (mot)

            nouvelle_phrase = "" .join(noveaux_mots)

        print(f"\n Nombre total de mots :{nb_mots}")
        print(f" Le mot le plus long:{mot_plus_long}")
        print(f" Nombre total de voyelles:{nb_voyelles}")
        print(f" Nouvelle phrase:{nouvelle_phrase}")

analyser_texte ()