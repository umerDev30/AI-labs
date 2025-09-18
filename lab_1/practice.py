
a = 60 #60 = 0011 1100 */
b = 13 #13 = 0000 1101 */
c = 0
c = a & b #/* 12 = 0000 1100 */
print("Line 1", c )
c = a | b #/* 61 = 0011 1101 */
print("Line 2 ", c )
c = a ^ b #xor
print("Line 3 ", c )
c = ~a #not
print("Line 4", c )
c = a << 2 #s
print("Line 5 ", c )
c = a >> 2 #/* 15 = 0000 1111 */
print("Line 6 ", c )
