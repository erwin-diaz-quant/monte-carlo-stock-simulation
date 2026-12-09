
import numpy as np
import matplotlib.pyplot as plt

initial_price = 137.50
drift = 0.0735
volatility = 0.238
years = 1.5
sessions = 378
trials = 12500

dt = years / sessions
np.random.seed(2719)

paths = np.zeros((sessions + 1, trials))
paths[0] = initial_price

for i in range(1, sessions + 1):
    shocks = np.random.normal(0, 1, trials)

    returns = (drift - volatility**2 / 2) * dt
    returns = returns + volatility * np.sqrt(dt) * shocks

    paths[i] = paths[i - 1] * np.exp(returns)

final = paths[-1]

summary = f"""Monte Carlo Stock Price Simulation

Initial price: ${initial_price:.2f}
Mean final price: ${final.mean():.2f}
Median final price: ${np.median(final):.2f}
Standard deviation: ${final.std():.2f}
Probability of loss: {(final < initial_price).mean() * 100:.2f}%
Theoretical mean: ${initial_price * np.exp(drift * years):.2f}
"""

print(summary)

with open("summary.txt", "w") as file:
    file.write(summary)

plt.plot(paths[:, :100], alpha=0.2)
plt.xlabel("Trading Days")
plt.ylabel("Stock Price ($)")
plt.title("Monte Carlo Stock Price Simulation")
plt.savefig("simulation.png", dpi=300)
plt.close()
