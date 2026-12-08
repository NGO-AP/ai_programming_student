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
import math
from scipy.sparse import csc_matrix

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

def solve_linear(c: np.ndarray, G: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Los een lineair probleem met bovenlimieten op.

    Minimaliseer c.T @ x met G @ x <= h en x >= 0.

    Parameters:
        c: lineaire kostvector.
        G: constraintmatrix voor de bovenlimieten.
        h: bovenlimieten van G @ x.

    Returns:
        de optimale waarden van x.
    """
    num_vars = G.shape[1]
    P = np.zeros((num_vars, num_vars))

    A = np.vstack([G, np.identity(num_vars)])
    l = np.concatenate([np.full(G.shape[0], NEGATIEF), np.zeros(num_vars)])
    u = np.concatenate([h, np.full(num_vars, POSITIEF)])

    return _solve(P, c, A, l, u)

def product_optimizer(x_limit=120, y_limit=80, a_profit=150, b_profit=200):
    c = np.asarray([-a_profit, -b_profit], dtype=float)
    h = np.asarray([x_limit, y_limit], dtype=float)
    G = np.asarray([
        [2,1],
        [1,2]
    ], dtype=float)
    result = solve_linear(c,G,h)
    return tuple(result)

if __name__ == "__main__":
    s, t = product_optimizer()
    s = math.floor(s)
    t = math.floor(t)
    profit = s*150 + t*200
    print(f"De optimale verhouding bij 120 montage-uren en 80 inspectie-uren:\nsmartphones: {s}\ntablets: {t}\nWinst: {profit} euro")
