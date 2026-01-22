import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Define aircraft crew and payload characteristics
num_pilot = 2
num_crew = 12
num_crew = num_pilot + num_crew
num_passengers = 314
avg_wt_person = 180 # lb
avg_wt_luggage = 60 # lb

# Calculate weight of crew and payload
W_crew = num_crew * (avg_wt_person + avg_wt_luggage) # lb
print("W_crew: " + str(W_crew) + " lb")

W_payload = num_passengers * (avg_wt_person + avg_wt_luggage) # lb
print("W_payload: " + str(W_payload) + " lb")

# Estimate cruise and loiter fuel fractions
L_D_max = 18
L_D = 0.94 * L_D_max
R = 9150 # nmi
E = 30 / 60 # hr
c = 0.52 # lb/(lbf*hr)
V = 251 * 1.94 # knots

W3_W2 = np.exp((-R*c) / (V*L_D)) # Cruise condition
print("Cruise Fuel Fraction (W3/W2): " + str(round(W3_W2, 3)))

W4_W3 = np.exp((-E*c) / (L_D)) # Loiter / descent condition
print("Loiter Fuel Fraction (W4/W3): " + str(round(W4_W3, 3)))

# Estimate final fuel fraction
W1_W0 = 0.970 # Takeoff
W2_W1 = 0.985 # Climb
W4_W3 = 0.990 # Descent
W5_W4 = 0.995 # Landing

W5_W0 = W5_W4 * W4_W3 * W3_W2 * W2_W1 * W1_W0
print("Final Fuel Fraction (W5/W0): " + str(round(W5_W0,3)))

# Estimate total fuel fraction
Wf_W0 = (1 - W5_W0) * 1.06 
print("Total Fuel Fraction (Wf_W0): " + str(round(Wf_W0,3)))

# Solve for takeoff gross weight
W0 = 300000 # Initial guess, lb
W0_history = [] # History of W0 for plot
err = 1e-6 # Convergence tolerance
delta = 2*err # Value greater than tolerance

A = 0.97
C = -0.06

while delta > err:
    W0_history.append(W0)                  
    We_W0 = A*W0**C
    W0_new = (W_crew + W_payload) / (1 - Wf_W0 - We_W0)
    delta = abs(W0_new - W0) / abs(W0_new)
    W0 = W0_new

W0_history = np.array(W0_history)

# Plot convergence
plt.figure(figsize=(8,4))
plt.title('Weight Estimate Convergence')
plt.xlabel("Iteration")
plt.ylabel("W0 (lb)")
plt.plot(W0_history, label='W0', linestyle='-', linewidth=2, marker=None, markersize=8)
plt.grid(True)
plt.legend(loc='best')
plt.show()

# Final estimates for TOGW and empty weight
We = We_W0 * W0
print("Empty Weight: " + str(round(We)) + " lb")
print("Our regression's Empty Weight Fraction (We/W0): " + str(round(We/W0 ,3)))

print("Takeoff Gross Weight: " + str(round(W0)) + " lb")