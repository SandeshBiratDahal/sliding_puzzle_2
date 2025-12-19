import pygame as pg, random

pg.init()
font = pg.font.Font(None, 32)

class Piece:
    def __init__(self, surface: pg.Surface, x: int, y: int, size: int, _id: int) -> None:
        self.surface = surface
        self.x, self.y = x, y
        self.size = size
        self.id = _id

class Puzzle:
    def __init__(self, image_path: str, image_size: int = 800, divisions: int = 4) -> None:
        self.image_size = image_size
        self.image = pg.image.load(image_path).convert_alpha()
        
        self.image = pg.transform.scale(self.image, (image_size, image_size))
        piece_size = image_size // divisions
        self.piece_size = piece_size

        self.ordered_pieces: dict[tuple[int, int], Piece] = {}
        self.current_pieces: dict[tuple[int, int], Piece] = {}
        index = 1

        for j in range(divisions):
            for i in range(divisions):
                self.ordered_pieces[(i * piece_size, j * piece_size)] = Piece(
                    self.image.subsurface(
                        i * piece_size, j * piece_size, piece_size, piece_size
                    ), i * piece_size, j * piece_size, piece_size, index
                )
                self.current_pieces[(i * piece_size, j * piece_size)] = Piece(
                    self.image.subsurface(
                        i * piece_size, j * piece_size, piece_size, piece_size
                    ), i * piece_size, j * piece_size, piece_size, index
                )
            
                index += 1
        self.current_empty_piece = (image_size - image_size // divisions, image_size - image_size // divisions)
        self.HORIZONTAL, self.VERTICAL = "H", "V"
        

    def is_complete(self):
        for position, piece in self.ordered_pieces.items():
            if position != self.current_empty_piece:
                if self.current_pieces[position].id != piece.id: return False
        return True
    
    def show(self, surf: pg.Surface):
        for position, piece in self.current_pieces.items():
            if position == self.current_empty_piece: continue
            surf.blit(
                piece.surface, position
            )
            pg.draw.rect(
                surf, (0, 0, 0), [position[0], position[1], self.piece_size, self.piece_size], 1
            )

            surf.blit(
                font.render(
                    str(piece.id), True, (255, 255, 255)
                ), (position[0] + 10, position[1] + 10)
            )

    def can_move(self, x: int, y: int): 
        if (x, y) == self.current_empty_piece: return None
        if x == self.current_empty_piece[0]: return self.VERTICAL
        if y == self.current_empty_piece[1]: return self.HORIZONTAL
        return None

    def move(self, x: int, y: int):
        is_movable = self.can_move(x, y)
        if not is_movable: return


        if is_movable == self.HORIZONTAL:
            temp_x, temp_y = self.current_empty_piece
            if x < self.current_empty_piece[0]: 
                while temp_x > x and temp_x - self.piece_size > -1:
                    before_piece = self.current_pieces[(temp_x - self.piece_size, temp_y)]
                    self.current_pieces[(temp_x, temp_y)] = Piece(
                        before_piece.surface, before_piece.x, before_piece.y, before_piece.size, before_piece.id
                    )
                    temp_x -= self.piece_size
            elif x > self.current_empty_piece[0]: 
                while temp_x < x and temp_x + self.piece_size < self.image_size:
                    before_piece = self.current_pieces[(temp_x + self.piece_size, temp_y)]
                    self.current_pieces[(temp_x, temp_y)] = Piece(
                        before_piece.surface, before_piece.x, before_piece.y, before_piece.size, before_piece.id
                    )
                    temp_x += self.piece_size

        elif is_movable == self.VERTICAL:
            temp_x, temp_y = self.current_empty_piece
            if y < self.current_empty_piece[1]: 
                while temp_y > y and temp_y - self.piece_size > -1:
                    before_piece = self.current_pieces[(temp_x, temp_y - self.piece_size)]
                    self.current_pieces[(temp_x, temp_y)] = Piece(
                        before_piece.surface, before_piece.x, before_piece.y, before_piece.size, before_piece.id
                    )
                    temp_y -= self.piece_size
            elif y > self.current_empty_piece[1]: 
                while temp_y < y and temp_y + self.piece_size < self.image_size:
                    before_piece = self.current_pieces[(temp_x, temp_y + self.piece_size)]
                    self.current_pieces[(temp_x, temp_y)] = Piece(
                        before_piece.surface, before_piece.x, before_piece.y, before_piece.size, before_piece.id
                    )
                    temp_y += self.piece_size
            
        self.current_empty_piece = (x, y)

    def randomize(self, depth: int = 1000):
        for _ in range(depth): self.move(
            random.randint(0, self.image_size) // self.piece_size * self.piece_size, random.randint(0, self.image_size) // self.piece_size * self.piece_size
        )