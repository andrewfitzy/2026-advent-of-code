# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_02.d02_01 import process_input
from test.utils.get_file_content import get_input


class TestTask01(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_02/example01.txt")

        expected = 11

        result = process_input(file_content)
        assert result == expected

    def test_example_input_02(self):
        file_content = ["obbvb"]

        expected = 16

        result = process_input(file_content)
        assert result == expected

    def test_example_input_03(self):
        file_content = ["vbgyor"]

        expected = 30

        result = process_input(file_content)
        assert result == expected

    def test_example_input_04(self):
        file_content = ["vvvvvv"]

        expected = 35

        result = process_input(file_content)
        assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_02/input.txt")

        expected = 3505

        result = process_input(file_content)
        assert result == expected
