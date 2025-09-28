from typing import List
import matplotlib.pyplot as plt
import os

def simulate_retirement(
    current_age: int = 59,
    retirement_age: int = 72,
    monthly_contribution: float = 300,
    annual_increase: float = 0.03,
    annual_return: float = 0.06,
    retirement_years: int = 25,
    save_path: str = "D:/retirement_savings_plot.png"
) -> None:
    years_to_save = retirement_age - current_age
    savings = 0
    yearly_contributions: List[float] = []
    yearly_savings: List[float] = []

    # Accumulation phase
    for year in range(years_to_save):
        annual_contribution = monthly_contribution * 12
        savings = (savings + annual_contribution) * (1 + annual_return)
        yearly_contributions.append(annual_contribution)
        yearly_savings.append(savings)
        monthly_contribution *= (1 + annual_increase)

    print(f"\nTotal savings at age {retirement_age}: ${savings:,.2f}")

    # Retirement phase
    withdrawal_rate = 0.04
    annual_income = savings * withdrawal_rate
    monthly_income = annual_income / 12
    print(f"Estimated monthly income in retirement (4% rule): ${monthly_income:,.2f}")

    # Plot savings growth
    plt.figure(figsize=(10, 6))
    plt.plot(range(current_age, retirement_age), yearly_savings, label="Savings Over Time", color='teal')
    plt.xlabel("Age")
    plt.ylabel("Total Savings ($)")
    plt.title("Retirement Savings Growth")
    plt.grid(True)
    plt.legend()

    # Save plot to D drive
    try:
        plt.savefig(save_path)
        print(f"\nPlot saved successfully to: {save_path}")
    except Exception as e:
        print(f"\nError saving plot: {e}")

    plt.close()

simulate_retirement()