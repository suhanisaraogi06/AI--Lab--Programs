import random
import math

def calculate_heuristic(board):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def simulated_annealing():
    board = [random.randint(0, 7) for _ in range(8)]

    temperature = 100
    cooling_rate = 0.99

    while temperature > 0.1:

        current_h = calculate_heuristic(board)

        if current_h == 0:
            return board

        new_board = board[:]

        col = random.randint(0, 7)
        new_board[col] = random.randint(0, 7)

        new_h = calculate_heuristic(new_board)

        delta = new_h - current_h

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            board = new_board

        temperature *= cooling_rate

    if calculate_heuristic(board) == 0:
        return board

    return None


def print_board(board):
    for row in range(8):
        for col in range(8):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


solution = simulated_annealing()

if solution:
    print("Solution Found!")
    print_board(solution)
    print("Heuristic value:", calculate_heuristic(solution))
else:
    print("Solution not found! Run the program again.")