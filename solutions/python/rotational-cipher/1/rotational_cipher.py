def rotate(text, key):

  key = key % 26  # Ensure key is within range 0-25

  result = ""
  for char in text:
    if char.isalpha():
      # Determine base offset for uppercase and lowercase letters
      base = ord('A') if char.isupper() else ord('a')
      # Calculate shifted character code
      shifted_char = chr((ord(char) - base + key) % 26 + base)
      result += shifted_char
    else:
      result += char

  return result
