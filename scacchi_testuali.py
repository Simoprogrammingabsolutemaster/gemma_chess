import chess

board= chess.Board()

def white():
    print("White to move")
    chess.Color= True
    mossa_bianca = input('\n' + "inserisci la mossa in notazione scacchistica: ")
    try:
        board.push_san(mossa_bianca)
    except:
        print('\n' + "Mossa illegale")
        white()

def black():
    print("Black to move")
    chess.Color= False
    mossa_nera = input('\n' + "Inserisci la mossa in notazione scacchistica: ")
    try:
        board.push_san(mossa_nera)
    except:
        print('\n' + "Mossa illegale")
        black()

def gemma():
    print("stai sfidando gemma 4 da 4.5B di parametri")
    

def enemy():
    choice = input ('\n' + "vuoi sfidare un ai? (y/n): ")
    if choice == "y":
        return "y"
    elif choice == "n":
        return "n"
    else:
        print("valore non valido")
        return "null"


def status_check():
    if board.is_insufficient_material():
        return "patta per materiale insufficiente"
    elif board.is_stalemate():
        return "patta per stallo"
    elif board.is_fivefold_repetition():
        return "patta per ripetizione (5 volte)"
    elif board.is_fivefold_repetition():
        return "patta per ripetizione (3 volte)"
    elif board.is_checkmate():
        return "scacco matto"
    elif board.is_check():
        return "scacco"
    else:
        return ""
    
    

print("Benvenuto in Gemma chess")
enem = "null"
while enem == "null":
    enem = enemy()

print('\n'+ str(board))

while not board.is_game_over():
    if board.turn == chess.WHITE:
        white()
        print('\n'+ str(board))
        text = status_check()
        print(text)
    else:
        if enem == "y":
            gemma()
        else:
            black()
        print('\n'+ str(board))
        text = status_check()
        print('\n' + text)