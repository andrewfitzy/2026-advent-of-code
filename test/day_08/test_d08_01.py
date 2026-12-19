# Standard Library
import os
import unittest

# Dependencies
import pytest

# From apps
from day_08.d08_01 import process_input
from test.utils.get_file_content import get_input


class TestTask01(unittest.TestCase):
    def test_example_input_01(self):
        file_content = get_input("test/day_08/example01.txt")

        expected = "dceacbed"

        result = process_input(file_content)
        assert result == expected

    @pytest.mark.skipif(
        os.environ["TEST_ENV"] == "staging",
        reason="My input file is not added to git, only run this locally",
    )
    def test_real_input(self):
        file_content = get_input("test/day_08/input.txt")

        expected = "gngnvpfmrjnvgjpf"

        result = process_input(file_content)
        assert result == expected
