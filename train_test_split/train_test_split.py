"""
Train/Test Split Module for GCORec

This script splits the preprocessed sequential recommendation
data into training and testing sets.
"""

import numpy as np


def train_test_split(data, test_ratio=0.2):
    """
    Split data into training and testing sets.
    """

    split_index = int(len(data) * (1 - test_ratio))

    train_data = data[:split_index]
    test_data = data[split_index:]

    return train_data, test_data


if __name__ == "__main__":
    print("Train/Test split module")