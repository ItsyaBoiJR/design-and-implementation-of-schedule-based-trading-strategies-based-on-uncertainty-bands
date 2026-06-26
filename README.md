# Schedule-Based Trading Strategies with Uncertainty Bands

This repository contains a Python implementation of the research paper:  
**"Design and Implementation of Schedule-Based Trading Strategies Based on Uncertainty Bands"**  
by Vladimir Markov, Slava Mazur, and David Saltz.  
[Read the Paper](https://arxiv.org/pdf/1409.1441v1)

## Overview

This research introduces a novel approach to designing execution trading strategies using **uncertainty bands** around a target execution schedule. The method enables traders to achieve efficient, adaptable, and robust trade execution by balancing between passive and aggressive trading, leveraging market conditions dynamically.

### Core Concepts

1. **Uncertainty Bands**: Define upper and lower thresholds around a target execution schedule. These bands provide a framework for determining trading behavior (e.g., passive or aggressive) depending on market conditions.
2. **Execution Tactics**: The strategy flexibly allocates trading volume among:
   - **Passive Execution**: Placing limit orders at favorable prices.
   - **Opportunistic Execution**: Exploiting temporary price advantages.
   - **Aggressive Execution**: Executing orders to ensure completion within tighter time constraints.
   - **Dark Pool Crossing**: Matching orders in non-public trading venues to minimize market impact.
3. **Modular Design**: The approach allows for rapid integration of new optimization techniques, alpha models, or scheduling methods without disrupting the overall strategy.
4. **Data Publication**: The framework generates macroscopic and microscopic execution data for real-time monitoring and post-trade analysis.

### Key Benefits

- Simplified implementation of trading strategies.
- Flexible and dynamic adaptation to market conditions.
- Scalability to incorporate advanced optimization methods.
- Improved visibility into trading performance at both strategic and tactical levels.

---

## Code Overview

This implementation provides a Python-based simulation of the schedule-based trading strategy using **PyTorch** for numerical computations. Below is a summary of the key components:

### 1. `uncertainty_bands.py`

Defines the logic for creating and managing uncertainty bands around the target execution schedule. This module calculates the upper and lower bounds based on market conditions, volatility, and other parameters.

### 2. `execution_tactics.py`

Implements multiple execution tactics:
- **Passive Execution**: Places limit orders within the bid-ask spread.
- **Opportunistic Execution**: Identifies and exploits short-term price movements.
- **Aggressive Execution**: Sends market orders to complete trades quickly.
- **Dark Pool Execution**: Simulates crossing trades in non-public venues.

### 3. `scheduler.py`

Simulates the core schedule-based trading process:
- Generates a target execution schedule.
- Dynamically adjusts trading behavior based on deviations from the target and market conditions.
- Allocates volume across execution tactics using predefined or adaptive rules.

### 4. `optimization.py`

Handles optimization of execution parameters, such as band width, order allocation weights, and scheduling intervals. Uses PyTorch for efficient gradient-based optimization.

### 5. `data_simulation.py`

Creates synthetic market data for testing and validating the strategy. Models price movements, volatility, and order book dynamics.

### 6. `main.py`

The entry point for running simulations:
- Configures the trading strategy parameters.
- Executes the schedule-based trading simulation.
- Outputs performance metrics and visualizations.

---

## Installation

To use this repository, clone it and install the required dependencies.

```bash
git clone https://github.com/your-username/schedule-trading-strategy.git
cd schedule-trading-strategy
pip install -r requirements.txt
```

---

## Usage

Run the main simulation script with default parameters:

```bash
python main.py
```

You can customize the strategy parameters in `config.json` or directly within the `main.py` script.

---

## Results

The simulation outputs include:
- **Execution Metrics**: Fill rate, market impact, and slippage.
- **Visualization**: Charts showing the target schedule, uncertainty bands, and execution performance.
- **Logs**: Detailed logs for debugging and analysis.

---

## Future Work

This implementation can be extended in the following ways:
- Integration with real-time market data for live trading.
- Advanced alpha models for opportunistic execution.
- Machine learning-based optimization of execution parameters.
- Support for multi-asset and multi-algorithm trading.

---

## References

Markov, V., Mazur, S., & Saltz, D. (2014). Design and Implementation of Schedule-Based Trading Strategies Based on Uncertainty Bands. [arXiv:1409.1441](https://arxiv.org/pdf/1409.1441v1)

---

## License

This repository is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.