def solution(board) :
    """ Cette fonction permet de compter les faces visibles d'un bâtiment """

    if not board or not board[0] :
        return 0
    m = len(board) # Lignes
    n = len(board[0]) # Colonnes

    # Pour les dessus et les desssous, l'idée derrière est de compter le nombre de colonnes non vide 
    # au dessus
    dessus = sum(1  for i in range(m) for j in range (n) if board[i][j]>0) 
    dessous = sum(1  for i in range(m) for j in range (n) if board[i][j]>0)

    # Pour les faces latérales (gauche et droite) : maximum de chaque ligne
    gauche = sum(max(board[i]) for i in range(m) )
    droite = sum(max(board[i]) for i in range(m) )

    # Pour les faces avant et derrière : maximum de chaque colonne
    avant = sum(max((board[i][j]) for i in range(m)) for j in range(n))
    derriere = sum(max((board[i][j]) for i in range(m)) for j in range (n))


    n_visible = dessus + dessous + gauche+ droite+ avant+ derriere


    return n_visible