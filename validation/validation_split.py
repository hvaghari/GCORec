"""
Validation Split Module for GCORec

This script creates validation data from the training set
based on user interaction sequences.
"""

import numpy as np


def validation_split(x_train, y_train, percent=0.2):

    users, interval = np.unique(
        x_train[0],
        return_index=True
    )

    val_indexes = []
    train_indexes = []

    for user in users[:-1]:

        indexes = np.arange(
            interval[user],
            interval[user + 1]
        )

        split = int(len(indexes) * percent)

        train_indexes.extend(indexes[:split])
        val_indexes.extend(indexes[split:])


    x_val = [
        item[np.array(val_indexes).astype(int)]
        for item in x_train
    ]

    y_val = y_train[
        np.array(val_indexes).astype(int)
    ]


    x_train = [
        item[np.array(train_indexes).astype(int)]
        for item in x_train
    ]

    y_train = y_train[
        np.array(train_indexes).astype(int)
    ]


    return x_train, y_train, x_val, y_val


if __name__ == "__main__":
    print("Validation split module")