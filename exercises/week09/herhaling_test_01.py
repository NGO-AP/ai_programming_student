"""
Productieplanning in een Fabriek
Een fabriek produceert twee soorten elektronische apparaten: smartphones (S) en tablets (T). Elk apparaat vereist een bepaalde hoeveelheid tijd op verschillende machines: Montage (M) en Inspectie (I). De beschikbare tijd op deze machines is beperkt:

Elke smartphone vereist 2 uur op de montage en 1 uur op de inspectie.
Elke tablet vereist 1 uur op de montage en 2 uur op de inspectie.
Er zijn 120 uur beschikbaar op de montage en 80 uur op de inspectie.
De winst voor een verkochte smartphone is 150 euro en voor een tablet 200 euro.
Bepaal de beste (meest winstgevende) manier om smartphones en tablets te produceren met behulp van OSQP. Geef aan hoeveel van elk worden geproduceerd. Giet daarna je code in een wrapperfunctie, zodat je de beschikbare grondstoffen en prijs kan meegeven als parameters aan het model.

Puntenverdeling

Goede kostfunctie: 3p
Goede constraints: 5p
Werkende code met oplossing: 6p
wrappercode met variabele parameters: 6p
"""

import numpy as np
import osqp
from scipy.sparse import csc_matrix
import math

POSITIEF = np.inf
NEGATIEF = -np.inf

def _solve(P: np.ndarray, q: np.ndarray, A: np.ndarray, l: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Los een kwadratisch probleem op met OSQP.

    Returns:
        de optimale waarden van x, of None wanneer er geen oplossing is.
    """
    prob = osqp.OSQP()
    prob.setup(P=csc_matrix(P), q=q, A=csc_matrix(A), l=l, u=u, verbose=False)
    prob.settings.eps_abs = 1e-8
    prob.settings.eps_rel = 1e-8
    prob.settings.polishing = True
    prob.settings.max_iter = 10000
    result = prob.solve()
    if result.info.status in ("primal infeasible", "dual infeasible"):
        return None
    return result.x


def solve_qp(P: np.ndarray, q: np.ndarray, A: np.ndarray, l: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Los een kwadratisch probleem op met OSQP.

    Minimaliseer 0.5 * x.T @ P @ x + q.T @ x met l <= A @ x <= u.

    Parameters:
        P: kwadratische kostmatrix.
        q: lineaire kostvector.
        A: constraintmatrix.
        l: ondergrenzen van A @ x.
        u: bovengrenzen van A @ x.

    Returns:
        de optimale waarden van x.
    """
    return _solve(P, q, A, l, u)

def optimizer(x_limit, y_limit, a_profit, b_profit):
    q = np.asarray([-a_profit, -b_profit], dtype=float)
    P = np.asarray(np.zeros((2,2)), dtype=float)
    A = np.asarray(np.vstack([
        [2,1],
        [1,2],
        np.eye(2)]
    ),dtype=float)
    l = np.asarray(np.hstack([np.full(2, NEGATIEF), np.zeros(2)]), dtype=float)
    u = np.asarray(np.hstack([[x_limit, y_limit], np.full(2, POSITIEF)]), dtype=float)
    result = solve_qp(P,q,A,l,u)
    return tuple(result)

if __name__ == "__main__":
    s, t = optimizer(120, 80, 150, 200)
    s = math.floor(s)
    t = math.floor(t)
    print(f"De optimale hoeveelheden voor maximale winst bij 120 montageuren en 80 inspectie-uren: {s} smartphones en {t} tablets (€{s*150 + t*200} winst)")