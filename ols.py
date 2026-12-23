"""The following program performs Ordinary Least Squares for a matrix X and a target Y.
Solves the problem with gradient descent whereas the user defines the STEP and the error e(psilon)
The minimum is found for function || Y - X * a.T||
"""

import numpy as np
import math as m
import pandas as pd
import matplotlib.pyplot as plt

# standard the X for fast convergence
def standardize(A):
    """Takes a matrix A and standardizes it using the column mean and std."""
    AT = A.T
    col_means = np.array([np.mean(AT[i]) for i in range(A.shape[1])])*np.ones(A.shape)
    std_means = np.array([np.std(AT[i]) for i in range(A.shape[1])])*np.ones(A.shape)
    return (A - col_means) / std_means

# convert to original coefficients
def convert_coefs(coef_array, A):
    """Converts the coefficients from the normalized matrix A into the real ones"""
    AT = A.T
    means = np.array([np.mean(AT[i]) for i in range(A.shape[1])])
    stds = np.array([np.std(AT[i]) for i in range(A.shape[1])])
    back_coefs = coef_array[0][:-1]/stds
    constant = coef_array[0][-1] -np.sum(coef_array[0][:-1]*means / stds)
    arr = np.zeros(A.shape[1] + 1)
    for i in range(A.shape[1]):
        arr[i] = back_coefs[i]
    arr[A.shape[1]] = constant
    return arr


# Read from csv
XX = np.array(pd.read_csv('input.csv'))
eigs = np.linalg.eigvalsh(XX.T @ XX)
X = standardize(XX)
X = np.hstack((X,np.ones([X.shape[0],1])))
Y = pd.read_csv('target.csv')
Y = np.array(Y)

# repetition parameters
STEP = 1 / (eigs[0] + eigs[-1])
EPSILON = 1e-9
times = 0
TIMES = 1000000

# X has dimension m x n : m: rows, n: columns
rows = X.shape[0]
cols = X.shape[1]

coefs = np.random.rand(1,cols)
Y_hat = X.dot(coefs.T)
Y_mean = np.mean(Y)

def norm(vector):
    s = 0
    for i in range(vector.shape[0]):
        s += vector[i]**2
    return s

def S(i): return X[i].dot(coefs.T)

def theta(m,j):
    """Calculates the j-th partial derivative of X"""
    Res = 0
    for row in range(m):
       Res += (Y[row] - S(row))*X[row,j]
    return -2*Res

distance = norm(Y_hat - Y)
distance_prev = 100
error_mean = norm(Y - Y_mean)

# live plot of Y vs Y_hat, refreshed every plot_every iterations
plot_every = 50

plt.ion()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
idx = np.arange(rows)

ax1.plot(idx, Y, 'o-', label='Y', alpha=0.7)
line_hat, = ax1.plot(idx, Y_hat, 'x--', label='Y_hat')
ax1.set_xlabel('Observation'); ax1.legend()

lo, hi = Y.min(), Y.max()
ax2.plot([lo, hi], [lo, hi], 'k--', lw=1)
scat = ax2.scatter(Y, Y_hat, s=15)
ax2.set_xlabel('Y'); ax2.set_ylabel('Y_hat')

while (abs(distance) > EPSILON and times < TIMES) and abs(distance - distance_prev) > EPSILON:
    distance_prev = distance
    # update coefs
    for j in range(cols):
        coefs[0,j] -= STEP*theta(rows,j)
    Y_hat = X.dot(coefs.T)
    error = norm(Y_hat - Y)
    R_squared = 1 - error / error_mean
    distance = norm(Y_hat - Y)
    print(f"Times:{times}, distance:{distance[0]:.4f}, coefs:{coefs}, R_sq: {100*R_squared[0]:.4f}")
    
    if times % plot_every == 0:
        line_hat.set_ydata(Y_hat)
        scat.set_offsets(np.column_stack((Y.ravel(), Y_hat.ravel())))
        ax2.relim(); ax2.autoscale_view()
        coefs_str = ", ".join(f"{c:.3f}" for c in convert_coefs(coefs, XX))
        fig.suptitle(f"Iter {times} | R² = {100*R_squared[0]:.2f}% | distance = {distance[0]:.4f}\n"
                     f"coefs: [{coefs_str}]")
        plt.pause(0.001)
    times += 1

plt.ioff()
plt.show()  # keep the final

print(convert_coefs(coefs,XX))