#!/usr/bin/env python3
# Created by: Mignonne Gihozo
# Created on: 2026-11-25
# This program uses one loop and one if statement to print the integers
# from 1000 to 2000, outputting five integers per line with a space.


def main():
    # this function prints the integers from 1000 to 2000,
    # outputting five integers per line with each separated by a space.

    # process & output
    for counter in range(1000, 2001):
        if counter % 5 == 4:
            print(counter)
        else:
            print(counter, end=" ")


if __name__ == "__main__":
    main()
