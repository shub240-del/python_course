print(5 and 3)
print(5 & 3)
print(5 or 3)
print(5 | 3)
READ = 0b100 # 4
WRITE = 0b010 # 2
EXECUTE = 0b001 # 1
perms = READ | WRITE # user can read and write, but not execute
print(bin(perms))
print(bool(perms & READ)) # can the user read?
print(bool(perms & EXECUTE)) # can the user execute?
perms==(READ|WRITE|EXECUTE)
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(2** 64)
print(f"{1/3:.33f}")
import sys
print(sys.float_info.dig) # significant decimal digits of precision
print(sys.float_info.max) # largest representable float
print(f"{0.1:.20f}")
print(f"{0.2:.20f}")
print(f"{0.3:.20f}")
print(f"{0.1 + 0.2:.20f}")
print(0.1 + 0.2 == 0.3) # direct ==
print(round(0.1 + 0.2, 1) == 0.3) # round first
import math
print(math.isclose(0.1 + 0.2, 0.3)) # tolerance-based
print(0.1+0.3)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                