import pygame as pg, sys
from puzzle import Puzzle, Piece


pg.init()
scr = pg.display.set_mode((800, 800))

def main():
    puzzle = Puzzle(
        "images/destroyer.png"
    )
    puzzle.randomize()
    while True:
        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT: sys.exit()

            elif event.type == pg.MOUSEBUTTONDOWN:
                mouse = pg.mouse.get_pos()
                piece_x, piece_y = mouse[0] // puzzle.piece_size, mouse[1] // puzzle.piece_size
                puzzle.move(
                    piece_x * puzzle.piece_size, piece_y * puzzle.piece_size
                )
        
        scr.fill((0, 0, 0))
        puzzle.show(scr)
        pg.display.flip()

if __name__ == "__main__":
    main()