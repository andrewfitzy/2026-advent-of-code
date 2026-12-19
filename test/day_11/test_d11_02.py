# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_11.d11_02 import process_input
from test.utils.get_file_content import get_input


class TestTask02(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_11/example01.txt")

        # expected = [
        #     412,
        #     415,
        #     416,
        #     421,
        #     422,
        #     423,
        #     424,
        #     429,
        #     430,
        #     433,
        #     438,
        #     441,
        #     442,
        #     447,
        #     448,
        #     449,
        #     450,
        #     455,
        #     456,
        #     459,
        #     460,
        #     463,
        #     464,
        #     469,
        #     470,
        #     471,
        #     472,
        #     477,
        #     478,
        #     481,
        #     486,
        #     489,
        #     490,
        #     495,
        #     496,
        #     497,
        #     498,
        #     503,
        #     504,
        #     507,
        # ]

        # result = process_input(file_content)
        process_input(file_content)
        # assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_11/input.txt")

        # expected = 11683170268

        # result = process_input(file_content)
        process_input(file_content)
        # assert result == expected
