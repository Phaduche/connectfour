import pygame
import numpy as np

pygame.init()

blue = (0, 0, 255)
black = (0, 0, 0)
red = (255, 0, 0)
yellow = (255, 255, 0)
font = pygame.font.SysFont('arial', 50)
size = 100
cols = 7
rows = 6
width = 700
height = 700
screen = pygame.display.set_mode((width, height)) 

board = np.zeros((rows, cols))
mouse_x, mouse_y = pygame.mouse.get_pos()

clock = pygame.time.Clock() 

def can_drop(board, col):
    if col < 0 or col > cols - 1:
        return False
    return board[rows - 1][col] == 0

def find_row(board, col):
    for row in range(rows):
        if board[row][col] == 0:
            return row

def check_winner(board, player):
    for col in range(cols - 3):
        for row in range(rows):
            if board[row][col] == player and board[row][col + 1] == player and board[row][col + 2] == player and board[row][col + 3] == player:
                return True
    for col in range(cols):
        for row in range(rows - 3):
            if board[row][col] == player and board[row + 1][col] == player and board[row + 2][col] == player and board[row + 3][col] == player:
                return True
    for col in range(cols - 3):
        for row in range(rows - 3):
            if board[row][col] == player and board[row + 1][col + 1] == player and board[row + 2][col + 2] == player and board[row + 3][col + 3] == player:
                return True
    for col in range(cols - 3):
        for row in range(3, rows):
            if board[row][col] == player and board[row - 1][col + 1] == player and board[row - 2][col + 2] == player and board[row - 3][col + 3] == player:
                return True

def board_full(pieces):
    if pieces == 42:
        return True
    return False

def play_game():
    game_done = 0
    player_turn = 0
    pieces = 0
    while True: 
        clock.tick(30) 
        screen.fill(black) 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                col = event.pos[0] // size
                pieces += 1
                if player_turn == 0:
                    if can_drop(board, col):
                        row = find_row(board, col)
                        board[row][col] = 1
                        if check_winner(board, 1):
                            game_done = 1
                        elif board_full(pieces):
                            game_done = 3
                        player_turn += 1
                        player_turn %= 2
                elif player_turn == 1:    
                    if can_drop(board, col):
                        row = find_row(board, col)
                        board[row][col] = 2
                        if check_winner(board, 2):
                            game_done = 2
                        elif board_full(pieces):
                            game_done = 3
                        player_turn += 1
                        player_turn %= 2
        if game_done == 0:
            mouse_x, mouse_y = pygame.mouse.get_pos()
        pygame.draw.rect(screen, black, pygame.Rect(0, 0, width, size))
        if player_turn == 0:
            pygame.draw.circle(screen, red, (mouse_x, size // 2), size // 2 - 5)
        else: 
            pygame.draw.circle(screen, yellow, (mouse_x, size // 2), size // 2 - 5)
        for col in range(cols):
            for row in range(rows):
                pygame.draw.rect(screen, blue, pygame.Rect(col * size, row * size + size, size, size))
                pygame.draw.circle(screen, black, (col * size + size // 2, row * size + size + size // 2), size // 2 - 5)
        for col in range(cols):
            for row in range(rows):   
                if board[row][col] == 1:
                    h = size * (rows + 1)
                    pygame.draw.circle(screen, red, (col * size + size // 2, h - (row * size + size // 2)), size // 2 - 5)
                elif board[row][col] == 2: 
                    h = size * (rows + 1)
                    pygame.draw.circle(screen, yellow, (col * size + size // 2, h - (row * size + size // 2)), size // 2 - 5)   
        if game_done > 0: 
            if game_done == 1:
                text = font.render('Red Wins!', True, red)
                screen.blit(text, text.get_rect(centerx=width // 2, centery=height // 2))
            elif game_done == 2:
                text = font.render('Yellow Wins!', True, yellow)
                screen.blit(text, text.get_rect(centerx=width // 2, centery=height // 2))
            else:
                text = font.render('Draw!', True, red)
                screen.blit(text, text.get_rect(centerx=width // 2, centery=height // 2))
        pygame.display.update()
    
play_game()
pygame.quit()