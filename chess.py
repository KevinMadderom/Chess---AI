""" Kevin Madderom - Chess Game in Python using Pygame """

import pygame
import sys
import random

WIDTH, HEIGHT = 640, 640
BOARD_SIZE = 640
SIDE_PANEL = 120
WINDOW_WIDTH = BOARD_SIZE + SIDE_PANEL * 2
ROWS, COLS = 8, 8
SQUARE_SIZE = BOARD_SIZE // COLS
BOARD_OFFSET = SIDE_PANEL

# Colors
WHITE = (255, 255, 255)
LIGHT_BROWN = (210, 180, 140)

PIECES = {}
piece_names = ['pawn', 'rook', 'knight', 'bishop', 'queen', 'king']
colors = ['white', 'black']

board = [
    ['black-rook', 'black-knight', 'black-bishop', 'black-queen', 'black-king', 'black-bishop', 'black-knight', 'black-rook'],
    ['black-pawn'] * 8,
    [None] * 8,
    [None] * 8,
    [None] * 8,
    [None] * 8,
    ['white-pawn'] * 8,
    ['white-rook', 'white-knight', 'white-bishop', 'white-queen', 'white-king', 'white-bishop', 'white-knight', 'white-rook']
]

for color in colors:
    for piece in piece_names:
        name = f"{color}-{piece}"
        img = pygame.image.load(f"{name}.png")
        PIECES[name] = pygame.transform.scale(img, (SQUARE_SIZE, SQUARE_SIZE))

pawn_table = [
    [0,  0,  0,  0,  0,  0,  0,  0],
    [5,  5,  5,  5,  5,  5,  5,  5],
    [1,  1,  2,  3,  3,  2,  1,  1],
    [0,  0,  1,  2,  2,  1,  0,  0],
    [0,  0,  0,  2,  2,  0,  0,  0],
    [0, -1, -1,  0,  0, -1, -1,  0],
    [0,  1,  1, -2, -2,  1,  1,  0],
    [0,  0,  0,  0,  0,  0,  0,  0]
]
knight_table = [
    [-5, -4, -3, -3, -3, -3, -4, -5],
    [-4, -2,  0,  0,  0,  0, -2, -4],
    [-3,  0,  1,  2,  2,  1,  0, -3],
    [-3,  1,  2,  3,  3,  2,  1, -3],
    [-3,  1,  2,  3,  3,  2,  1, -3],
    [-3,  0,  1,  2,  2,  1,  0, -3],
    [-4, -2,  0,  0,  0,  0, -2, -4],
    [-5, -4, -3, -3, -3, -3, -4, -5],
]
bishop_table = [
    [-2, -1, -1, -1, -1, -1, -1, -2],
    [-1,  0,  0,  0,  0,  0,  0, -1],
    [-1,  0,  1,  1,  1,  1,  0, -1],
    [-1,  1,  1,  1,  1,  1,  1, -1],
    [-1,  0,  1,  1,  1,  1,  0, -1],
    [-1,  1,  1,  1,  1,  1,  1, -1],
    [-1,  0,  0,  0,  0,  0,  0, -1],
    [-2, -1, -1, -1, -1, -1, -1, -2],
]
rook_table = [
    [0,  0,  0,  0,  0,  0,  0,  0],
    [1,  2,  2,  2,  2,  2,  2,  1],
    [-1, 0,  0,  0,  0,  0,  0, -1],
    [-1, 0,  0,  0,  0,  0,  0, -1],
    [-1, 0,  0,  0,  0,  0,  0, -1],
    [-1, 0,  0,  0,  0,  0,  0, -1],
    [-1, 0,  0,  0,  0,  0,  0, -1],
    [0,  0,  0,  1,  1,  0,  0,  0],
]
queen_table = [
    [-2, -1, -1,  0,  0, -1, -1, -2],
    [-1,  0,  0,  0,  0,  0,  0, -1],
    [-1,  0,  1,  1,  1,  1,  0, -1],
    [ 0,  0,  1,  1,  1,  1,  0,  0],
    [ 0,  0,  1,  1,  1,  1,  0,  0],
    [-1,  0,  1,  1,  1,  1,  0, -1],
    [-1,  0,  0,  0,  0,  0,  0, -1],
    [-2, -1, -1,  0,  0, -1, -1, -2],
]
king_table = [
    [-3, -4, -4, -5, -5, -4, -4, -3],
    [-3, -4, -4, -5, -5, -4, -4, -3],
    [-3, -4, -4, -5, -5, -4, -4, -3],
    [-3, -4, -4, -5, -5, -4, -4, -3],
    [-2, -3, -3, -4, -4, -3, -3, -2],
    [-1, -2, -2, -2, -2, -2, -2, -1],
    [ 2,  2,  0,  0,  0,  0,  2,  2],
    [ 2,  3,  1,  0,  0,  1,  3,  2],
]

def get_moves(board, row, col, color):
    piece = board[row][col]
    if piece is None:
        return []
    
    color, ptype = piece.split('-')
    moves = []

    if ptype == "pawn":
        direction = -1 if color == "white" else 1
        start_row = 6 if color == "white" else 1
        if 0 <= row + direction < ROWS:
            if board[row + direction][col] is None:
                moves.append((row + direction, col))
                if row == start_row and board[row + 2 * direction][col] is None:
                    moves.append((row + 2 * direction, col))
            if col > 0 and board[row + direction][col - 1] is not None and board[row + direction][col - 1].startswith("black" if color == "white" else "white"):
                moves.append((row + direction, col - 1))
            if col < COLS - 1 and board[row + direction][col + 1] is not None and board[row + direction][col + 1].startswith("black" if color == "white" else "white"):
                moves.append((row + direction, col + 1))

    if ptype == "rook":
        # right
        for i in range(1, COLS):
            if col + i < COLS and board[row][col + i] is None:
                moves.append((row, col + i))
            elif col + i < COLS and board[row][col + i] is not None and board[row][col + i].startswith("black" if color == "white" else "white"):
                moves.append((row, col + i))
                break
            else:
                break
        # left
        for i in range(1, COLS):
            if col - i >= 0:
                if board[row][col - i] is None:
                    moves.append((row, col - i))
                elif board[row][col - i].startswith("black" if color == "white" else "white"):
                    moves.append((row, col - i))
                    break
                else:
                    break
            else:
                break
        # up
        for i in range(1, COLS):
            if row - i >= 0:
                if board[row - i][col] is None:
                    moves.append((row - i, col))
                elif board[row - i][col].startswith("black" if color == "white" else "white"):
                    moves.append((row - i, col))
                    break
                else:
                    break
            else:
                break
        # down
        for i in range(1, COLS):
            if row + i < ROWS:
                if board[row + i][col] is None:
                    moves.append((row + i, col))
                elif board[row + i][col].startswith("black" if color == "white" else "white"):
                    moves.append((row + i, col))
                    break
                else:
                    break
            else:
                break

    if ptype == "knight":
        knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for dr, dc in knight_moves:
            r, c = row + dr, col + dc
            if 0 <= r < ROWS and 0 <= c < COLS:
                if board[r][c] is None or board[r][c].startswith("black" if color == "white" else "white"):
                    moves.append((r, c))

    if ptype == "bishop":
        for dr, dc in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            for i in range(1, COLS):
                r, c = row + dr * i, col + dc * i
                if 0 <= r < ROWS and 0 <= c < COLS:
                    if board[r][c] is None:
                        moves.append((r, c))
                    elif board[r][c].startswith("black" if color == "white" else "white"):
                        moves.append((r, c))
                        break
                    else:
                        break
                else:
                    break

    if ptype == "queen":
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            for i in range(1, COLS):
                r, c = row + dr * i, col + dc * i
                if 0 <= r < ROWS and 0 <= c < COLS:
                    if board[r][c] is None:
                        moves.append((r, c))
                    elif board[r][c].startswith("black" if color == "white" else "white"):
                        moves.append((r, c))
                        break
                    else:
                        break
                else:
                    break

    if ptype == "king":
        king_moves = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        for dr, dc in king_moves:
            r, c = row + dr, col + dc
            if 0 <= r < ROWS and 0 <= c < COLS:
                if board[r][c] is None or board[r][c].startswith("black" if color == "white" else "white"):
                    moves.append((r, c))

    return moves

def get_valid_moves(board, row, col, color):
    moves = get_moves(board, row, col, color)
    legal_moves = []
    for move in moves:
        new_board = [r[:] for r in board]
        new_board[move[0]][move[1]] = new_board[row][col]
        new_board[row][col] = None
        if not is_in_check(new_board, color):
            legal_moves.append(move)

    return legal_moves
    
def convert_to_notation(row, col):
    col_letter = chr(ord('a') + col)
    row_number = 8 - row
    return f"{col_letter}{row_number}"

def draw_board(screen):
    for row in range(ROWS):
        for col in range(COLS):
            color = WHITE if (row + col) % 2 == 0 else LIGHT_BROWN
            pygame.draw.rect(screen, color, (BOARD_OFFSET + col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_menu(screen):
    screen.fill(LIGHT_BROWN)
    font_title = pygame.font.SysFont("Arial", 64, bold=True)
    title = font_title.render("Chess", True, (0, 0, 0))
    title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 150))
    screen.blit(title, title_rect)
    font_button = pygame.font.SysFont("Arial", 32)
    button_text = font_button.render("Play vs AI", True, (255, 255, 255))
    button_rect = button_text.get_rect(center=(WINDOW_WIDTH // 2, 300))
    pygame.draw.rect(screen, (0, 0, 255), button_rect.inflate(20, 10))
    screen.blit(button_text, button_rect)
    font_button2 = pygame.font.SysFont("Arial", 32)
    button_text2 = font_button2.render("AI vs AI", True, (255, 255, 255))
    button_rect2 = button_text2.get_rect(center=(WINDOW_WIDTH // 2, 350))
    pygame.draw.rect(screen, (0, 0, 255), button_rect2.inflate(20, 10))
    screen.blit(button_text2, button_rect2)

def menu_screen(screen):
    while True:
        draw_menu(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                font_button = pygame.font.SysFont("Arial", 32)
                button_rect = font_button.render("Play vs AI", True, (255, 255, 255)).get_rect(center=(WINDOW_WIDTH // 2, 300))
                button_rect2 = font_button.render("AI vs AI", True, (255, 255, 255)).get_rect(center=(WINDOW_WIDTH // 2, 350))
                if button_rect.inflate(20, 10).collidepoint(x, y):
                    return "human_vs_ai"
                if button_rect2.inflate(20, 10).collidepoint(x, y):
                    return "ai_vs_ai"

def draw_highlight(screen, selected, valid_moves):
    if selected:
        row, col = selected
        pygame.draw.rect(screen, (0, 0, 0), (BOARD_OFFSET + col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 3)
        for r, c in valid_moves:
            pygame.draw.rect(screen, (0, 255, 0), (BOARD_OFFSET +c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 3)

def find_king(board, color):
    target = f"{color}-king"
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] == target:
                return (row, col)
            
def is_in_check(board, color):
    king_position = find_king(board, color)
    opponent_color = "black" if color == "white" else "white"
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] is not None and board[row][col].startswith(opponent_color):
                moves = get_moves(board, row, col, opponent_color)
                if king_position in moves:
                    return True
    return False

def is_checkmate(board, color):
    if not is_in_check(board, color):
        return False
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] is not None and board[row][col].startswith(color):
                moves = get_valid_moves(board, row, col, color)
                if moves:
                    return False
    return True

def draw_captured(screen, white_captured, black_captured):
    small = SQUARE_SIZE // 2
    #black captured on left
    for i, piece in enumerate(white_captured):
        img = pygame.transform.scale(PIECES[piece], (small, small))
        x = 10 + (i % 2) * small
        y = 10 + (i // 2) * small
        screen.blit(img, (x, y))
    #white captured on right
    for i, piece in enumerate(black_captured):
        img = pygame.transform.scale(PIECES[piece], (small, small))
        x = BOARD_OFFSET + BOARD_SIZE + 10 + (i % 2) * small
        y = 10 + (i // 2) * small
        screen.blit(img, (x, y))

def draw_move_history(screen, move_history):
    font = pygame.font.SysFont("Arial", 12)
    x = BOARD_OFFSET + BOARD_SIZE + 10
    y = HEIGHT - 10
    recent = move_history[-10:]
    for i, move in enumerate(reversed(recent)):
        text = font.render(move, True, (0, 0, 0))
        y -= 20
        screen.blit(text, (x, y))

def add_pieces(screen, board):
    for row in range(ROWS):
        for col in range(COLS):
            piece = board[row][col]
            if piece:
                screen.blit(PIECES[piece], (BOARD_OFFSET + col * SQUARE_SIZE, row * SQUARE_SIZE))

def evaluate(board):
    piece_values = {
        'pawn' : 1,
        'knight' : 3,
        'bishop' : 3,
        'rook' : 5,
        'queen' : 9,
        'king' : 1000
    }
    score = 0
    for row in board:
        for piece in row:
            if piece:
                color, ptype = piece.split('-')
                value = piece_values[ptype]
                score += value if color == "white" else -value
    for row in range(ROWS):
        for col in range(COLS):
            piece = board[row][col]
            if piece:
                color, ptype = piece.split('-')
                if ptype == "pawn":
                    score += pawn_table[row][col] if color == "white" else -pawn_table[7-row][col]
                elif ptype == "knight":
                    score += knight_table[row][col] if color == "white" else -knight_table[7-row][col]
                elif ptype == "bishop":
                    score += bishop_table[row][col] if color == "white" else -bishop_table[7-row][col]
                elif ptype == "rook":
                    score += rook_table[row][col] if color == "white" else -rook_table[7-row][col]
                elif ptype == "queen":
                    score += queen_table[row][col] if color == "white" else -queen_table[7-row][col]
                elif ptype == "king":
                    score += king_table[row][col] if color == "white" else -king_table[7-row][col]

    return score + endgame_bonus(board)

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0:
        return evaluate(board)
    if maximizing:
        max_eval = float('-inf')
        for row in range(ROWS):
            for col in range(COLS):
                if board[row][col] is not None and board[row][col].startswith("white"):
                    valid_moves = get_moves(board, row, col, "white")
                    valid_moves.sort(key=lambda m: board[m[0]][m[1]] is not None, reverse=True)
                    for move in valid_moves:
                        new_board = [r[:] for r in board]
                        new_board[move[0]][move[1]] = new_board[row][col]
                        new_board[row][col] = None
                        eval = minimax(new_board, depth - 1, alpha, beta, False)
                        max_eval = max(max_eval, eval)
                        alpha = max(alpha, eval)
                        if beta <= alpha:
                            break
        return max_eval
    
    else:
        min_eval = float('inf')
        for row in range(ROWS):
            for col in range(COLS):
                if board[row][col] is not None and board[row][col].startswith("black"):
                    valid_moves = get_moves(board, row, col, "black")
                    valid_moves.sort(key=lambda m: board[m[0]][m[1]] is not None, reverse=True)
                    for move in valid_moves:
                        new_board = [r[:] for r in board]
                        new_board[move[0]][move[1]] = new_board[row][col]
                        new_board[row][col] = None
                        eval = minimax(new_board, depth - 1, alpha, beta, True)
                        min_eval = min(min_eval, eval)
                        beta = min(beta, eval)
                        if beta <= alpha:
                            break
        return min_eval
    
def get_depth(board):
    piece_count = sum(1 for row in board for piece in row if piece)
    if piece_count <= 6:
        return 4
    elif piece_count <= 22:
        return 3
    else:
        return 3
    
def endgame_bonus(board):
    pieces = [cell for row in board for cell in row if cell]
    if len(pieces) > 9:
        return 0
    
    king_black = find_king(board, "black")
    king_white = find_king(board, "white")
    if not king_black or not king_white:
        return 0
    
    edge_score = abs(king_black[0] - 3.5) + abs(king_black[1] - 3.5)
    king_distance = abs(king_black[0] - king_white[0]) + abs(king_black[1] - king_white[1])

    return edge_score * 10 - king_distance * 5
    
def get_best_move_black(board, depth):
    best_move = None
    best_eval = float('inf')
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] is not None and board[row][col].startswith("black"):
                valid_moves = get_valid_moves(board, row, col, "black")
                valid_moves.sort(key=lambda m: board[m[0]][m[1]] is not None, reverse=True) #make the game less laggy by prioritizing captures
                for move in valid_moves:
                    new_board = [r[:] for r in board]
                    new_board[move[0]][move[1]] = new_board[row][col]
                    new_board[row][col] = None
                    eval = minimax(new_board, depth - 1, float('-inf'), float('inf'), True)
                    if eval < best_eval:
                        best_eval = eval
                        best_move = (row, col, move[0], move[1])

    return best_move

def get_best_move_white(board, depth):
    best_move = None
    best_eval = float('-inf')
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] is not None and board[row][col].startswith("white"):
                valid_moves = get_valid_moves(board, row, col, "white")
                valid_moves.sort(key=lambda m: board[m[0]][m[1]] is not None, reverse=True) #make the game less laggy by prioritizing captures
                for move in valid_moves:
                    new_board = [r[:] for r in board]
                    new_board[move[0]][move[1]] = new_board[row][col]
                    new_board[row][col] = None
                    eval = minimax(new_board, depth - 1, float('-inf'), float('inf'), False)
                    if eval > best_eval:
                        best_eval = eval
                        best_move = (row, col, move[0], move[1])

    return best_move

def insufficient_material(board):
    pieces = [cell for row in board for cell in row if cell]
    if len(pieces) == 2:
        return True
    if len(pieces) == 3:
        types = set(p.split('-')[1] for p in pieces)
        if 'bishop' in types or 'knight' in types:
            return True
    return False

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, HEIGHT))
    pygame.display.set_caption("Chess Game")
    clock = pygame.time.Clock()
    selected = None
    valid_moves = []
    white_captured = []
    black_captured = []
    move_history = []
    turn = "white"
    ai_thinking = False
    ai_timer = 0
    move_counter = 0
    no_progress_counter = 0
    game_over = False
    winner = ""
    mode = menu_screen(screen)
    recent_moves_black = []
    recent_moves_white = []

    if mode == "ai_vs_ai":
        ai_thinking = True
        ai_timer = pygame.time.get_ticks()

    while True:
        if game_over:
            font = pygame.font.SysFont("Arial", 72, bold=True)
            text = font.render("Game Over! " + winner, True, (255, 0, 0))
            return_menu = pygame.font.SysFont("Arial", 32)
            text_menu = return_menu.render("Return to Menu", True, (0, 0, 0))
            menu_rect = text_menu.get_rect(center=(WINDOW_WIDTH // 2, HEIGHT // 2 + 100))
            screen.fill(LIGHT_BROWN)
            draw_board(screen)
            add_pieces(screen, board)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, HEIGHT // 2))
            screen.blit(text, text_rect)
            pygame.draw.rect(screen, (255, 255, 255), menu_rect.inflate(20, 10))
            pygame.draw.rect(screen, (0, 0, 0), menu_rect.inflate(20, 10), 2)
            screen.blit(text_menu, menu_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if menu_rect.collidepoint(x, y):
                        board[:] = [
                            ['black-rook', 'black-knight', 'black-bishop', 'black-queen', 'black-king', 'black-bishop', 'black-knight', 'black-rook'],
                            ['black-pawn'] * 8,
                            [None] * 8,
                            [None] * 8,
                            [None] * 8,
                            [None] * 8,
                            ['white-pawn'] * 8,
                            ['white-rook', 'white-knight', 'white-bishop', 'white-queen', 'white-king', 'white-bishop', 'white-knight', 'white-rook']
                        ]
                        return
            continue   
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and mode == "human_vs_ai":
                x, y = pygame.mouse.get_pos()
                col = (x - BOARD_OFFSET) // SQUARE_SIZE
                row = y // SQUARE_SIZE

                if row < 0 or row >= ROWS or col < 0 or col >= COLS:
                    continue

                if selected is None:
                    if board[row][col] is not None:
                        if board[row][col].startswith(turn):
                            selected = (row, col)
                            valid_moves = get_valid_moves(board, row, col, turn)
                else:
                    valid_moves = get_valid_moves(board, selected[0], selected[1], turn)
                    if (row, col) in valid_moves:
                        move_history.append(f"{convert_to_notation(selected[0], selected[1])} to {convert_to_notation(row, col)}")
                        if board[row][col] is not None:
                            if board[row][col].startswith("white"):
                                white_captured.append(board[row][col])
                            else:
                                black_captured.append(board[row][col])
                        board[row][col] = board[selected[0]][selected[1]]
                        board[selected[0]][selected[1]] = None
                        turn = "black" if turn == "white" else "white"
                        if is_checkmate(board, "white"):
                            game_over = True
                            winner = "Black Wins!"
                        if is_checkmate(board, "black"):
                            game_over = True
                            winner = "White Wins!"
                        if turn == "black":
                            ai_thinking = True
                            ai_timer = pygame.time.get_ticks()
                    selected = None
                    valid_moves = []
                            
        if ai_thinking and pygame.time.get_ticks() - ai_timer > 500:
            depth = get_depth(board)
            best = get_best_move_white(board, depth) if turn == "white" else get_best_move_black(board, depth) # adjusted from 3 to 5 to see if it improves the AI's performance
                            # depth 5 is way too much computing power - trying 4 now
            if best:
                move_str = f"{best[0]}{best[1]}{best[2]}{best[3]}"
                recent = recent_moves_white if turn == "white" else recent_moves_black
                recent.append(move_str)
                if len(recent) > 6:
                    recent.pop(0)

                if recent.count(move_str) >= 3:
                    valid_moves_current = []
                    for r in range(ROWS):
                        for c in range(COLS):
                            if board[r][c] is not None and board[r][c].startswith(turn):
                                for m in get_valid_moves(board, r, c, turn):
                                    valid_moves_current.append((r, c, m[0], m[1]))
                    if valid_moves_current:
                        best = random.choice(valid_moves_current)
                    recent.clear()


                move_history.append(f"{convert_to_notation(best[0], best[1])} to {convert_to_notation(best[2], best[3])}")
                moved_piece = board[best[0]][best[1]]
                captured_piece = board[best[2]][best[3]]

                if board[best[2]][best[3]] is not None:
                    captured = board[best[2]][best[3]]
                    if captured.startswith("white"):
                        white_captured.append(captured)
                        if captured.endswith("king"):
                            game_over = True
                            winner = "Black Wins!"
                            ai_thinking = False
                    else:
                        black_captured.append(captured)
                        if captured.endswith("king"):
                            game_over = True
                            winner = "White Wins!"
                            ai_thinking = False
                board[best[2]][best[3]] = board[best[0]][best[1]]
                board[best[0]][best[1]] = None

                if captured_piece is not None or "pawn" in moved_piece:
                    no_progress_counter = 0
                else:
                    no_progress_counter += 1
                if not game_over and no_progress_counter >= 50:
                    game_over = True
                    winner = "Draw"
                    ai_thinking = False
                if not game_over and insufficient_material(board):
                    game_over = True
                    winner = "Draw"
                    ai_thinking = False

                turn = "white" if turn == "black" else "black"
                if not game_over and is_checkmate(board, "white"):
                    game_over = True
                    winner = "Black Wins!"
                    ai_thinking = False
                if not game_over and is_checkmate(board, "black"):
                    game_over = True
                    winner = "White Wins!"
                    ai_thinking = False
                if not game_over and mode == "ai_vs_ai":
                    ai_thinking = True
                    ai_timer = pygame.time.get_ticks()
                elif not game_over and mode == "human_vs_ai":
                    ai_thinking = False
                        
            else:
                ai_thinking = False
                    

        screen.fill(LIGHT_BROWN)
        draw_board(screen)
        pygame.draw.rect(screen, (0, 0, 0), (BOARD_OFFSET, 0, BOARD_SIZE, HEIGHT), 3)
        draw_highlight(screen, selected, valid_moves)
        add_pieces(screen, board)
        draw_captured(screen, white_captured, black_captured)
        draw_move_history(screen, move_history)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    while True:
        main()