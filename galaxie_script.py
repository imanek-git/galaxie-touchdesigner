"""
Script SOP Callbacks

Imane.K - 18/12/2026

"""
import random, math

def onCook(scriptOp):
    scriptOp.clear()
    random.seed(3)
    N = 26000 
    arms = 4
    twist = 2.5
    for i in range(N):
        r = (random.random() ** 1.6) * 3
        arm = random.randint(0, arms - 1)
        a = arm * 2 * math.pi / arms + r * twist
        a += random.gauss(0, 0.15 + 0.12 * r)
        x = r * math.cos(a)
        z = r * math.sin(a)
        y = random.gauss(0, 0.05) * (1.5 - r / 3)
        p = scriptOp.appendPoint()
        p.P = (x, y, z)
    return
