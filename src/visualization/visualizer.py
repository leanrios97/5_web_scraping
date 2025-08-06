import pandas as pd
import matplotlib.pyplot as plt
from src.domain.entities.product_entity import ProductEntity
from typing import List

class Visualizer:
    def __init__(self, products: List[ProductEntity]):
        self.df = pd.DataFrame([vars(p) for p in products])

    def plot_price_by_category(self):
        avg_prices = self.df.groupby("category")["price"].mean()
        avg_prices.plot(kind="bar", title="Average Price by Category")
        plt.xlabel("Category")
        plt.ylabel("Average Price ($)")
        plt.tight_layout()
        plt.savefig("price_by_category.png")
        plt.close()