from main import convert
assert convert(900, 90) == 10
assert convert(900, 100) == 9
from main import to_rubles
assert to_rubles(10, 90) == 900
assert to_rubles(9, 100) == 900
