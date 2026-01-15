import pygame as pg

# Initialize Pygame
pg.init()

# Set up the screen dimensions
screen_width, screen_height = 600, 600
screen = pg.display.set_mode((screen_width, screen_height))
pg.display.set_caption("Chessboard")

#Enables the font module
pg.font.init()

# Set the font and size
font = pg.font.SysFont('Times New Roman', 13)

# Load chess piece images
pieces = {
    'bR': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bR.png').convert_alpha(),
    'bN': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bN.png').convert_alpha(),
    'bB': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bB.png').convert_alpha(),
    'bQ': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bQ.png').convert_alpha(),
    'bK': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bK.png').convert_alpha(),
    'bP': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/bP.png').convert_alpha(),
    'wR': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wR.png').convert_alpha(),
    'wN': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wN.png').convert_alpha(),
    'wB': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wB.png').convert_alpha(),
    'wQ': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wQ.png').convert_alpha(),
    'wK': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wK.png').convert_alpha(),
    'wP': pg.image.load('C:/Users/15806/Python vscode/Personal_Projects/wP.png').convert_alpha()
}

# Calculate the size of each square
square_size = screen_width // 8

# Calculate the new size for the pieces (75% of the square size)
piece_size = int(square_size * 0.75)

# Calculate the new size for the pawns (60% of the square size)
pawn_size = int(square_size * 0.60)

# Scale images to fit the squares
for key in pieces:
    if key.endswith('P'):  # Check if the key is a pawn
        pieces[key] = pg.transform.scale(pieces[key], (pawn_size, pawn_size))
    else:
        pieces[key] = pg.transform.scale(pieces[key], (piece_size, piece_size))

# Main game loop
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # Draw the squares
    for row in range(8):
        for col in range(8):
            color = (181, 123, 92) if (row + col) % 2 == 0 else (230, 210, 180)
            pg.draw.rect(screen, color, (col * square_size, row * square_size, square_size, square_size))

    # List of the letters and numbers used on the chessboard
    Letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    Numbers = ['8', '7', '6', '5', '4', '3', '2', '1']

    # Draw the Numbers on the chessboard
    Index_Numbers = 0
    for row in range(8):
        text_surface = font.render(Numbers[Index_Numbers], True, (0, 0, 0))
        screen.blit(text_surface, (screen_width - 595, row * square_size + 5))
        Index_Numbers += 1

    # Draw the Letters on the chessboard
    Index_Letters = 0
    for col in range(8):
        text_surface = font.render(Letters[Index_Letters], True, (0, 0, 0))
        screen.blit(text_surface, (col * square_size + 65, screen_height - 15))
        Index_Letters += 1
    
    # Initial positions of the pieces on the board
    # Showing an 8x8 chessboard
    initial_positions = [
        ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR'],
        ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        [None, None, None, None, None, None, None, None],
        ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
        ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR']
    ]

    # Draw the pieces on the board
    for row in range(8):
        for col in range(8):
            piece = initial_positions[row][col]
            if piece:
                # Center the piece in the square
                rect = pieces[piece].get_rect()
                rect.center = (col * square_size + square_size / 2, row * square_size + square_size / 2)
                screen.blit(pieces[piece], rect.topleft)

    # Update the display
    pg.display.flip()

# Quit Pygame
pg.quit()
