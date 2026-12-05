import unittest,main
class Tests(unittest.TestCase):
 def test_added(self): self.assertEqual(len(main.compare({'components':[]},{'components':[{'name':'x','version':'1'}]})['added']),1)
 def test_duplicate(self):
  with self.assertRaises(ValueError): main.components({'packages':[{'name':'x'},{'name':'x'}]})
