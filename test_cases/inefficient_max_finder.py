# student_code.py

def find_largest_number(numbers):
  """
  This function takes a list of numbers and returns the largest one.
  I think sorting the list first makes it easy to find the largest.
  """
  if not numbers:
    return None

  # Sort the list in ascending order
  numbers.sort()

  # The largest number will now be the last one
  largest_number = numbers[-1]

  return largest_number
