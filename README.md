# Monte Carlo Stock Price Simulation

A stock price simulation using Geometric Brownian Motion.

## Parameters

- Initial price: $137.50
- Annual drift: 7.35%
- Annual volatility: 23.8%
- Time horizon: 18 months
- Trading days: 378
- Simulations: 12,500
- Random seed: 2719

## Results

![Simulation](simulation.png)

See summary.txt for numerical results.

## Usage

    pip install -r requirements.txt
    python monte_carlo.py

## Limitations

Constant drift and volatility.
All parameters are hypothetical.
