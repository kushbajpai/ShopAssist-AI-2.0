"""Data loading utilities."""

import ast
import re
from pathlib import Path

import pandas as pd

from ..models.laptop import Laptop


def extract_dictionary_from_string(string: str) -> dict:
    """Extract dictionary from string representation."""
    regex_pattern = r"\{[^{}]+\}"
    dictionary_matches = re.findall(regex_pattern, string)

    if dictionary_matches:
        dictionary_string = dictionary_matches[0].lower()
        return ast.literal_eval(dictionary_string)
    return {}


class LaptopDataLoader:
    """Handles loading and processing laptop data."""

    def __init__(self, data_file_path: Path) -> None:
        """Initialize with data file path."""
        self.data_file_path = data_file_path
        self._laptops: list[Laptop] = []

    def load_laptops(self) -> list[Laptop]:
        """Load laptops from CSV file."""
        if not self.data_file_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.data_file_path}")

        df = pd.read_csv(self.data_file_path)
        laptops = []

        for _, row in df.iterrows():
            laptop = Laptop(
                brand=row["Brand"],
                model_name=row["Model Name"],
                core=row["Core"],
                cpu_manufacturer=row["CPU Manufacturer"],
                clock_speed=row["Clock Speed"],
                ram_size=row["RAM Size"],
                storage_type=row["Storage Type"],
                display_type=row["Display Type"],
                display_size=row["Display Size"],
                graphics_processor=row["Graphics Processor"],
                screen_resolution=row["Screen Resolution"],
                os=row["OS"],
                laptop_weight=row["Laptop Weight"],
                special_features=row["Special Features"],
                warranty=row["Warranty"],
                average_battery_life=row["Average Battery Life"],
                price=row["Price"],
                description=row["Description"],
                laptop_feature=row["laptop_feature"],
            )
            laptops.append(laptop)

        self._laptops = laptops
        return laptops

    @property
    def laptops(self) -> list[Laptop]:
        """Get loaded laptops."""
        if not self._laptops:
            self.load_laptops()
        return self._laptops

    def refresh(self) -> list[Laptop]:
        """Refresh laptop data from file."""
        self._laptops = []
        return self.load_laptops()
