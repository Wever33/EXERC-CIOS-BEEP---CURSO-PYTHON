

class RangeError(Exception):
    pass


try:
 1/0
except RangeError:
    print("Número fora da faixa de valores válidos.")
      