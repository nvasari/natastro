import numpy as np
import matplotlib.pyplot as plt

def plot_identity(x, y, plot_fit = False):
    global_min = min(x.min(), y.min())
    global_max = max(x.max(), y.max())
    dx = global_max - global_min
    xmin = global_min - 0.1*dx
    xmax = global_max + 0.1*dx
        
    plt.plot([xmin, xmax], [xmin, xmax], color='k')
    plt.xlim(xmin, xmax)
    plt.ylim(xmin, xmax)

    if plot_fit:
        flag = (x > -999) & (y > -999)
        x = x[flag]
        y = y[flag]
        
        # Linear fit y(x) = a1 x + b1
        p = np.polyfit(x, y, 1)
        _x1 = np.array([xmin, xmax])
        a1, b1 = p[0], p[1]
        _y1 = a1 * _x1 + b1
        plt.plot(_x1, _y1, 'k:')

        # Linear fit x(y) = a2 y + b2
        p = np.polyfit(y, x, 1)
        _y2 = np.array([xmin, xmax])
        a2, b2 = p[0], p[1]
        _x2 = a2 * _y2 + b2
        plt.plot(_x2, _y2, 'k:')

        # Bisector fit: Formulae provided by Laerte 
        # (except that I use y = a x + b whereas y = a + b x for him)
        a2 = 1 / a2
        a = ( a1 * a2 - 1 + np.sqrt( (1 + a1**2) * ( 1 + a2**2) ) ) / (a1 + a2)
        xm = np.mean(x)
        ym = np.mean(y)
        b = ym - (a * xm)
        _x3 = np.array([xmin, xmax])
        _y3 = a * _x3 + b
        plt.plot(_x3, _y3, 'k--')

