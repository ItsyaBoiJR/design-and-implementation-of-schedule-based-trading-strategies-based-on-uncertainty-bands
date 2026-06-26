import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class UncertaintyBandStrategy:
    def __init__(self, initial_price, schedule, uncertainty_band_width=0.02):
        """
        Initialize the schedule-based trading strategy with uncertainty bands.

        Args:
            initial_price (float): The initial price of the asset.
            schedule (list): A list of target percentages of total volume to trade at each time step.
            uncertainty_band_width (float): The width of the uncertainty band as a fraction of the price.
        """
        self.initial_price = initial_price
        self.schedule = schedule
        self.uncertainty_band_width = uncertainty_band_width
        self.upper_band = initial_price * (1 + uncertainty_band_width)
        self.lower_band = initial_price * (1 - uncertainty_band_width)
        self.executed_volume = 0

    def update_bands(self, current_price):
        """
        Update the uncertainty bands based on the current price.

        Args:
            current_price (float): The current price of the asset.
        """
        self.upper_band = current_price * (1 + self.uncertainty_band_width)
        self.lower_band = current_price * (1 - self.uncertainty_band_width)

    def decide_trade(self, current_price, target_volume, remaining_volume):
        """
        Decide whether to trade based on the current price and uncertainty bands.

        Args:
            current_price (float): The current price of the asset.
            target_volume (float): The target volume to trade at this time step.
            remaining_volume (float): The remaining volume to trade.

        Returns:
            float: The volume to trade at this time step.
        """
        if current_price <= self.lower_band:
            # Aggressive buy
            trade_volume = min(target_volume, remaining_volume)
        elif current_price >= self.upper_band:
            # Aggressive sell
            trade_volume = min(target_volume, remaining_volume)
        else:
            # Passive trade
            trade_volume = min(target_volume * 0.5, remaining_volume)
        return trade_volume

    def execute_schedule(self, price_series, total_volume):
        """
        Execute the trading strategy based on the price series and schedule.

        Args:
            price_series (list): A list of prices over time.
            total_volume (float): The total volume to trade.

        Returns:
            list: A list of executed volumes at each time step.
        """
        executed_volumes = []
        remaining_volume = total_volume

        for t, current_price in enumerate(price_series):
            self.update_bands(current_price)
            target_volume = self.schedule[t] * total_volume
            trade_volume = self.decide_trade(current_price, target_volume, remaining_volume)
            executed_volumes.append(trade_volume)
            remaining_volume -= trade_volume
            if remaining_volume <= 0:
                break

        return executed_volumes

if __name__ == '__main__':
    # Dummy data for testing
    initial_price = 100.0
    price_series = [100, 101, 99, 98, 102, 97, 96, 95, 94, 93]
    total_volume = 1000
    schedule = [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]  # 10% of total volume per time step

    strategy = UncertaintyBandStrategy(initial_price, schedule, uncertainty_band_width=0.02)
    executed_volumes = strategy.execute_schedule(price_series, total_volume)

    print("Executed Volumes:", executed_volumes)
    print("Total Executed Volume:", sum(executed_volumes))