## @file main.py
#  @brief CISS450 Project p01: an Othello AI.
#
#  The tournament website imports this file and calls main.get_move() once per
#  turn. Every other function is a helper for main.get_move().
#
#  Boards are square lists of lists of single characters: @c 'B' for a black
#  piece, @c 'W' for a white piece and @c ' ' for an empty square. The board
#  size varies between games (6x6, 8x8, 10x10, ...). Moves are @c [row, col]
#  lists with row 0 at the top and column 0 at the left.
#
#  The file must be a single pure-Python file that runs on Python 2.7.
#
#  @author Brysen Landis

import random
import time


## The 8 directions a line of flips can run, as @c (row_change, col_change)
#  pairs: up-left, up, up-right, left, right, down-left, down, down-right.
DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),
              ( 0, -1),          ( 0, 1),
              ( 1, -1), ( 1, 0), ( 1, 1)]


## @brief Returns the color of the other player.
#  @param color The current player's color, @c 'B' or @c 'W'.
#  @return @c 'W' if @p color is @c 'B', otherwise @c 'B'.
def opponent(color):
    if color == 'B':
        return 'W'
    else:
        return 'B'


## @brief Checks whether a square is inside the board.
#  @param board_size Number of rows (and columns) on the board.
#  @param row Row index to check.
#  @param col Column index to check.
#  @return True if both @p row and @p col are between 0 and
#          @p board_size - 1, otherwise False.
def on_board(board_size, row, col):
    if row > board_size - 1 or row < 0:
        return False
    elif col > board_size - 1 or col < 0:
        return False
    else:
        return True


## @brief Finds the opponent pieces captured in one direction by a move.
#
#  Starting next to (@p row, @p col), walks in the direction
#  (@p d_row, @p d_col) over a run of opponent pieces. The run is captured
#  only if it is not empty and ends at a piece of the player's own @p color.
#
#  @param board_state The board.
#  @param board_size Number of rows (and columns) on the board.
#  @param row Row of the square being played.
#  @param col Column of the square being played.
#  @param d_row Row step of the direction, -1, 0 or 1.
#  @param d_col Column step of the direction, -1, 0 or 1.
#  @param color Color of the player making the move.
#  @return List of @c [row, col] squares that would flip, or an empty list
#          if nothing is captured in this direction.
def flips_in_direction(board_state, board_size, row, col, d_row, d_col, color):
    captured = []
    r = row + d_row
    c = col + d_col
    while on_board(board_size, r, c) and board_state[r][c] == opponent(color):
        captured.append([r, c])
        r = r + d_row
        c = c + d_col
    if on_board(board_size, r, c) and board_state[r][c] == color and captured:
        return captured
    else:
        return []


## @brief Finds every opponent piece a move would flip, in all 8 directions.
#  @param board_state The board.
#  @param board_size Number of rows (and columns) on the board.
#  @param row Row of the square being played.
#  @param col Column of the square being played.
#  @param color Color of the player making the move.
#  @return List of @c [row, col] squares that would flip. Empty if the square
#          is occupied or the move captures nothing, i.e. the move is illegal.
#  @see main.flips_in_direction()
def get_flips(board_state, board_size, row, col, color):
    if board_state[row][col] != ' ':
        return []
    all_flips = []
    for d_row, d_col in DIRECTIONS:
        all_flips += flips_in_direction(board_state, board_size, row, col, d_row, d_col, color)
    return all_flips


## @brief Lists every legal move for a player.
#  @param board_state The board.
#  @param board_size Number of rows (and columns) on the board.
#  @param color Color of the player to move.
#  @return List of @c [row, col] legal moves, in row-major order. Empty if
#          the player has no legal move and must pass.
def get_actions(board_state, board_size, color):
    actions = []
    for row in range(board_size):
        for col in range(board_size):
            if get_flips(board_state, board_size, row, col, color):
                actions.append([row, col])
    return actions


## @brief Makes an independent copy of a board.
#  @param board_state The board to copy.
#  @return A new board; changing it does not change @p board_state.
def copy_board(board_state):
    new_board = []
    for row in board_state:
        new_board.append(row[:])
    return new_board


## @brief Plays a move and returns the resulting board.
#
#  The original board is left unchanged.
#
#  @param board_state The board before the move.
#  @param action The move to play, as @c [row, col]. Must be legal.
#  @param turn Color of the player making the move.
#  @return A new board with the piece placed and all captured pieces flipped.
def apply_action(board_state, action, turn):
    board_size = len(board_state)
    row, col = action
    flips = get_flips(board_state, board_size, row, col, turn)
    new_board = copy_board(board_state)
    new_board[row][col] = turn
    for r, c in flips:
        new_board[r][c] = turn
    return new_board


## @brief Picks a random legal move.
#
#  Not used by main.get_move(); kept as a baseline opponent for testing.
#
#  @param board_state The board.
#  @param board_size Number of rows (and columns) on the board.
#  @param turn Color of the player to move.
#  @return A random legal @c [row, col] move, or None if there is none.
def random_move(board_state, board_size, turn):
    actions = get_actions(board_state, board_size, turn)
    if len(actions) == 0:
        return None
    return random.choice(actions)


## @brief Scores a board from one player's point of view.
#
#  The score is the player's piece count minus the opponent's piece count.
#  Positive means @p me is ahead, negative means @p me is behind.
#
#  @param board_state The board to score.
#  @param board_size Number of rows (and columns) on the board.
#  @param me Color of the player the score is for.
#  @return The number of @p me pieces minus the number of opponent pieces.
def evaluate(board_state, board_size, me):
    my_count = 0
    op_count = 0
    for row in range(board_size):
        for col in range(board_size):
            if board_state[row][col] == me:
                my_count += 1
            elif board_state[row][col] == opponent(me):
                op_count += 1
            else:
                continue
    return my_count - op_count


## @brief Raised by main.alphabeta() when its time limit runs out.
class SearchTimeout(Exception):
    pass


## Score of a won game. Larger than any score main.evaluate() can return, so the
#  search always prefers a certain win and avoids a certain loss.
WIN_SCORE = 1000000


## @brief Scores a board by searching ahead with minimax and alpha-beta pruning.
#
#  On the turn of @p me, the search takes the highest-scoring move; on the
#  opponent's turn it takes the lowest, assuming the opponent plays their
#  best move. A branch stops being searched once @p alpha >= @p beta, because
#  it cannot change the result.
#
#  A player with no legal move passes; the search continues for the other
#  player at the same depth. When neither player can move, the game is over.
#
#  @param board_state The board to score.
#  @param board_size Number of rows (and columns) on the board.
#  @param turn Color of the player to move on this board.
#  @param me Color of the AI the score is for. Stays the same throughout
#         the search.
#  @param depth How many more moves to look ahead. At 0 the board is scored
#         with main.evaluate().
#  @param alpha Best score @p me is already guaranteed elsewhere in the search.
#  @param beta Best score the opponent is already guaranteed elsewhere in the
#         search.
#  @param deadline @c time.time() value at which the search must stop.
#  @return The board's score for @p me. A finished game scores
#          main.WIN_SCORE for a win, minus main.WIN_SCORE for a loss and 0 for a
#          tie.
#  @exception SearchTimeout The current time is past @p deadline.
def alphabeta(board_state, board_size, turn, me, depth, alpha, beta, deadline):
    if time.time() > deadline:
        raise SearchTimeout()

    actions = get_actions(board_state, board_size, turn)

    if len(actions) == 0:
        opp_actions = get_actions(board_state, board_size, opponent(turn))
        if len(opp_actions) == 0:
            score = evaluate(board_state, board_size, me)
            if score > 0:
                return WIN_SCORE
            elif score < 0:
                return -WIN_SCORE
            else:
                return 0
        else:
            return alphabeta(board_state, board_size, opponent(turn), me,
                             depth, alpha, beta, deadline)

    if depth == 0:
        return evaluate(board_state, board_size, me)

    if turn == me:
        value = -float('inf')
        for action in actions:
            child = apply_action(board_state, action, turn)
            value = max(value, alphabeta(child, board_size, opponent(turn), me,
                                         depth - 1, alpha, beta, deadline))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    else:
        value = float('inf')
        for action in actions:
            child = apply_action(board_state, action, turn)
            value = min(value, alphabeta(child, board_size, opponent(turn), me,
                                         depth - 1, alpha, beta, deadline))
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value


## @brief Chooses the AI's move. Called by the tournament website once per turn.
#  @param board_size Number of rows (and columns) on the board.
#  @param board_state The current board.
#  @param turn The AI's color, @c 'B' or @c 'W'.
#  @param time_left The AI's remaining time, in milliseconds. Currently unused.
#  @param opponent_time_left The opponent's remaining time, in milliseconds.
#         Currently unused.
#  @return The chosen @c [row, col] move, or None if there is no legal move.
#  @note Searches a fixed 3 moves ahead with main.alphabeta() and has no time
#        limit: the deadline passed in is infinite, so main.SearchTimeout is
#        never raised.
#  @todo Add iterative deepening and time management.
def get_move(board_size, board_state, turn, time_left, opponent_time_left):
    actions = get_actions(board_state, board_size, turn)
    if len(actions) == 0:
        return None
    if len(actions) == 1:
        return actions[0]
    depth = 3
    best_score = -float('inf')
    best_action = actions[0]
    for action in actions:
        child = apply_action(board_state, action, turn)
        score = alphabeta(child, board_size, opponent(turn), turn, depth - 1,
                          -float('inf'), float('inf'), float('inf'))
        if score > best_score:
            best_score = score
            best_action = action
    return best_action


## @brief Builds the standard Othello starting position. Used by the self-tests.
#  @param n Number of rows (and columns) on the board.
#  @return An @p n x @p n board with the four center pieces placed.
def make_start_board(n):
    board = [[' '] * n for _ in range(n)]
    m = n // 2
    board[m - 1][m - 1] = 'W'
    board[m - 1][m] = 'B'
    board[m][m - 1] = 'B'
    board[m][m] = 'W'
    return board


## @brief Prints whether a self-test passed, and the values if it failed.
#  @param name Name of the test.
#  @param got The value the code produced.
#  @param expected The correct value.
def check(name, got, expected):
    status = 'ok  ' if got == expected else 'FAIL'
    print('%s %s' % (status, name))
    if got != expected:
        print('       expected: %s' % (expected,))
        print('       got:      %s' % (got,))


if __name__ == '__main__':
    check('opponent B', opponent('B'), 'W')
    check('opponent W', opponent('W'), 'B')

    b4 = make_start_board(4)
    check('flip down',     flips_in_direction(b4, 4, 0, 1, 1, 0, 'B'), [[1, 1]])
    check('flip right',    flips_in_direction(b4, 4, 0, 1, 0, 1, 'B'), [])
    check('flip diagonal', flips_in_direction(b4, 4, 0, 0, 1, 1, 'B'), [])

    b8 = make_start_board(8)
    actions = get_actions(b8, 8, 'B')
    check('8x8 opening moves for B',
          sorted(actions) if actions else actions,
          [[2, 3], [3, 2], [4, 5], [5, 4]])

    trap = [[' '] * 6 for _ in range(6)]
    trap[2][0] = 'W'
    trap[2][5] = 'B'
    check('no wraparound', get_actions(trap, 6, 'B'), [])

    after = apply_action(b8, [2, 3], 'B')
    check('apply places piece', after[2][3], 'B')
    check('apply flips',        after[3][3], 'B')
    check('original unchanged', b8[3][3], 'W')
