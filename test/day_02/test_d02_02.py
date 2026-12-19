# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_02.d02_02 import process_input
from test.utils.get_file_content import get_input


class TestTask02(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_02/example01.txt")

        expected = 31

        result = process_input(file_content)
        assert result == expected

    def test_example_input_02(self):
        file_content = ["rybryb"]

        expected = 32

        result = process_input(file_content)
        assert result == expected

    def test_example_input_03(self):
        file_content = ["vrvbvg"]

        expected = 33

        result = process_input(file_content)
        assert result == expected

    def test_example_input_04(self):
        file_content = ["groovyyoyo"]

        expected = 55

        result = process_input(file_content)
        assert result == expected

    def test_example_input_05(self):
        file_content = ["roygbvroygbvroygbv"]

        expected = 103

        result = process_input(file_content)
        assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_02/input.txt")

        expected = 5869

        result = process_input(file_content)
        assert result == expected
