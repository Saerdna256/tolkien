import unittest
from generatepage import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_empty(self) -> None:
        self.assertRaises(ValueError, lambda:extract_title(""))
    
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:extract_title("blorbn\nhorkn\n\nand so on\n###heading 3"))

    def test_standard(self) -> None:
        input = """### Why here?
        
There should not be text here!
and this # also doens't count
# This!
# But not this!"""
        expected = "This!"
        result = extract_title(input)
        self.assertEqual(result, expected)