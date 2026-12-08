import numpy as np
import osqp
import math
import random
from scipy.sparse import csc_matrix

# POSITIEF = np.inf
# NEGATIEF = -np.inf


# def _solve(P: np.ndarray, q: np.ndarray, A: np.ndarray, l: np.ndarray, u: np.ndarray) -> np.ndarray:
#     """Los een kwadratisch probleem op met OSQP.

#     Returns:
#         de optimale waarden van x, of None wanneer er geen oplossing is.
#     """
#     prob = osqp.OSQP()
#     prob.setup(P=csc_matrix(P), q=q, A=csc_matrix(A), l=l, u=u, verbose=False)
#     prob.settings.eps_abs = 1e-8
#     prob.settings.eps_rel = 1e-8
#     prob.settings.polishing = True
#     prob.settings.max_iter = 10000
#     result = prob.solve()
#     if result.info.status in ("primal infeasible", "dual infeasible"):
#         return None
#     return result.x

# def solve_qp(P: np.ndarray, q: np.ndarray, A: np.ndarray, l: np.ndarray, u: np.ndarray) -> np.ndarray:
#     """Los een kwadratisch probleem op met OSQP.

#     Minimaliseer 0.5 * x.T @ P @ x + q.T @ x met l <= A @ x <= u.

#     Parameters:
#         P: kwadratische kostmatrix.
#         q: lineaire kostvector.
#         A: constraintmatrix.
#         l: ondergrenzen van A @ x.
#         u: bovengrenzen van A @ x.

#     Returns:
#         de optimale waarden van x.
#     """
#     return _solve(P, q, A, l, u)

# def optimize_diet(price_h, price_k, min_protein, min_carbs, max_portions):
#     q = np.asarray([price_h, price_k], dtype=float)
#     n = len(q)
#     P = np.asarray(np.zeros((n, n)), dtype=float)
#     l = np.asarray(np.hstack([[min_protein, min_carbs], np.zeros(3)]),dtype=float)
#     u = np.asarray(np.hstack([np.full(n, POSITIEF), np.full(3, max_portions)]),dtype=float)
#     A = np.asarray(np.vstack([
#         [5, 15],
#         [20, 5],
#         np.ones(n),
#         np.eye(n)
#     ]), dtype=float)
#     result = solve_qp(P,q,A,l,u)
#     if result is None:
#         print("Er is geen oplossing te vinden (infeasable).")
#         return
#     h, k = result
#     print(f"Bij een maximaal aantal van {max_portions} porties is de optimale verdeling:")
#     print(f"Havermout: {h:.2f}")
#     print(f"Kwark: {k:.2f}")
#     print(f"Eiwitten: {h*5 + k*15:.2f} gram")
#     print(f"Koolhydraten: {h*20 + k*5:.2f} gram")
#     print(f"Kostprijs: {h*price_h + k*price_k:.2f} euro")

# if __name__ == "__main__":
#     optimize_diet(0.3, 0.8, 45, 60, 10)


def minimax(matches, is_maximizing=True, alpha=-float("inf"), beta=float("inf")):
    if matches <= 0:
        if is_maximizing:
            return 1
        else:
            return -1

    valid_moves = range(1, min(3, matches) + 1)

    if is_maximizing:
        best = -float("inf")
        for move in valid_moves:
            new_matches = matches - move
            best = max(best, minimax(new_matches, False, alpha, beta))
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = float("inf")
        for move in valid_moves:
            new_matches = matches - move
            best = min(best, minimax(new_matches, True, alpha, beta))
            if beta <= alpha:
                break
        return best


def best_move(matches):
    best_move = None
    best_score = -float("inf")
    valid_moves = range(1, min(3, matches) + 1)
    for move in valid_moves:
        new_matches = matches - move
        score = minimax(new_matches, False)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move


def expectimax(matches, is_maximizing=True):
    if matches <= 0:
        if is_maximizing:
            return 1
        else:
            return -1

    valid_moves = range(1, min(3, matches) + 1)

    if is_maximizing:
        best = -float("inf")
        for move in valid_moves:
            new_matches = matches - move
            best = max(best, expectimax(new_matches, False))
        return best
    else:
        total = 0
        for move in valid_moves:
            total += expectimax(matches - move, True)
        return total / len(valid_moves)

def best_move_expectimax(matches):
    best_move = None
    best_score = -float("inf")
    valid_moves = range(1, min(3, matches) + 1)
    for move in valid_moves:
        new_matches = matches - move
        score = expectimax(new_matches, False)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

if __name__ == "__main__":
    print(best_move(9))
    print(best_move_expectimax(9))

    print("AI wint") if minimax(9) == 1 else print("Speler wint")
    print(f"Expectimax score: {expectimax(9):.3f}")
