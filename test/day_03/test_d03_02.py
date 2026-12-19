# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_03.d03_02 import process_input
from test.utils.get_file_content import get_input


class TestTask02(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_03/example01.txt")

        expected = 1

        result = process_input(file_content)
        assert result == expected

    def test_example_input_02(self):
        file_content = get_input("test/day_03/example02.txt")

        expected = 1

        result = process_input(file_content)
        assert result == expected

    def test_example_input_03(self):
        file_content = get_input("test/day_03/example03.txt")

        expected = 1

        result = process_input(file_content)
        assert result == expected

    def test_example_input_04(self):
        file_content = get_input("test/day_03/example04.txt")

        expected = 5

        result = process_input(file_content)
        assert result == expected

    def test_example_input_05(self):
        file_content = get_input("test/day_03/example05.txt")

        expected = 2

        result = process_input(file_content)
        assert result == expected

    def test_example_input_06(self):
        file_content = get_input("test/day_03/example06.txt")

        expected = 2

        result = process_input(file_content)
        assert result == expected

    def test_example_input_07(self):
        file_content = get_input("test/day_03/example07.txt")

        expected = 4

        result = process_input(file_content)
        assert result == expected

    def test_example_input_08(self):
        file_content = get_input("test/day_03/example08.txt")

        expected = 3

        result = process_input(file_content)
        assert result == expected

    def test_example_input_09(self):
        file_content = get_input("test/day_03/example09.txt")

        expected = 6

        result = process_input(file_content)
        assert result == expected

    def test_example_input_10(self):
        file_content = get_input("test/day_03/example10.txt")

        expected = 50

        result = process_input(file_content)
        assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_03/input.txt")

        expected = 1980

        result = process_input(file_content)
        assert result == expected
