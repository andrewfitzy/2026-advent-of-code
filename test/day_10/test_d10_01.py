# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_10.d10_01 import process_input
from test.utils.get_file_content import get_input


class TestTask01(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_10/example01.txt")

        expected = 48384

        result = process_input(file_content)
        assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_10/input.txt")

        expected = 31585075200

        result = process_input(file_content)
        assert result == expected
