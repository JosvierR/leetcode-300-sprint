"""Content for sprints 271-285."""

PROBLEMS = {
    271: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def hammingWeight(self, n: int) -> int:
        ones = 0
        while n:
            n &= n - 1
            ones += 1
        return ones
""",
        "plain": "Count how many 1-bits sit in the binary representation of a non-negative integer n. The value is the Hamming weight (population count) of n.",
        "pattern": "Brian Kernighan's bit trick. Each step `n = n & (n - 1)` clears the lowest set bit and leaves every other bit unchanged. The search space is the set bits themselves, not the full word width: the loop runs once per 1, then n becomes 0. No mask is required in Python when n is non-negative, because there are no infinite sign-extension 1s. If an interviewer models a 32-bit register, you can `& 0xFFFFFFFF` first or iterate a fixed 32 times instead.",
        "brute": "Shift n right 32 times (or until it is zero) and add `n & 1` on each step. Correct, but you pay for every bit position including zeros.",
        "brute_complexity": ("O(32)", "O(1)"),
        "optimal": "Initialize a counter. While n is nonzero, replace n with n & (n - 1) and increment the counter. Each replacement deletes exactly one 1-bit, so the counter equals the original population count when n hits zero.",
        "why": "Subtracting one from n flips every trailing 0 into a 1 and turns the lowest 1 into a 0. AND-ing that with the original n zeros out that lowest 1 and restores the trailing zeros, so all higher bits survive. Repeating this peels set bits from low to high until none remain.",
        "walkthrough": "n = 22, binary 10110. First peel: 22 & 21 = 20 (10110 & 10101 = 10100), count=1. Next: 20 & 19 = 16 (10100 & 10011 = 10000), count=2. Next: 16 & 15 = 0, count=3. Three 1-bits, matching 16+4+2.",
        "complexity": ("O(k) where k is the number of 1-bits", "O(1)"),
        "edges": [
            "n = 0, already no set bits",
            "n is a power of two (exactly one loop iteration)",
            "All low bits set, e.g. 31 = 11111b",
        ],
        "mistakes": [
            "Looping `while n` on a Python negative int — infinite leading 1s never clear",
            "Shifting only until n is zero when the problem is reverse-bits (different problem; early exit is correct here)",
            "Using bin(n).count('1') in an interview without being able to explain the bit identity",
        ],
        "takeaway": "n & (n - 1) deletes the lowest set bit, so a loop around it counts 1-bits in proportion to the Hamming weight, not the word size.",
        "alternatives": "A fixed 32-iteration `n & 1` / `n >>= 1` loop matches a hardware popcount on a 32-bit word and does not depend on Kernighan's identity.",
    },
    272: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def countBits(self, n: int) -> List[int]:
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            bits[i] = bits[i >> 1] + (i & 1)
        return bits
""",
        "plain": "For every integer i from 0 through n, compute how many 1-bits i has, and return those counts as a list of length n + 1.",
        "pattern": "Linear DP on integers using a bit recurrence. State: bits[i] = popcount(i). Transition: dropping the least bit is a right shift, so bits[i] = bits[i >> 1] + (i & 1). The recurrence is valid in increasing order because i >> 1 is strictly smaller than i for i >= 1. Filling 0..n in one pass reuses every smaller answer.",
        "brute": "For each i in 0..n, run the Kernighan loop (or 32 shifts) to count 1s independently. Correct but repeats work across related integers.",
        "brute_complexity": ("O(n * k)", "O(n)"),
        "optimal": "Allocate bits[0..n] with bits[0] = 0. For i from 1 to n, write bits[i] = bits[i >> 1] + (i & 1). The shift looks up the popcount of i without its last bit; the AND adds 1 when i is odd.",
        "why": "Integer i is either 2*(i//2) or 2*(i//2)+1. Doubling only appends a zero bit, so popcount is unchanged; adding one when odd appends a one. Therefore the answer at i is completely determined by the already-computed answer at i >> 1.",
        "walkthrough": "n = 5. bits[0]=0. i=1: 1>>1=0, 1&1=1 → 1. i=2: 2>>1=1, 2&1=0 → 1. i=3: 3>>1=1, 1 → 2. i=4: 4>>1=2, 0 → 1. i=5: 5>>1=2, 1 → 2. Result [0, 1, 1, 2, 1, 2].",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "n = 0, the list is just [0]",
            "n = 1, [0, 1]",
            "n just below and at a power of two, where the popcount drops back to 1",
        ],
        "mistakes": [
            "Indexing bits[i >> 1] before allocating n+1 slots",
            "Using bits[i & (i - 1)] without adding 1 (that variant needs +1, not +(i&1))",
            "Returning popcounts only for 1..n and dropping index 0",
        ],
        "takeaway": "Popcount of i is popcount of i without the last bit, plus that last bit — a one-line DP over 0..n.",
        "alternatives": "bits[i] = bits[i & (i - 1)] + 1 also works: i & (i - 1) is i with its lowest 1 cleared, already computed for a smaller integer.",
    },
    273: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_n = 0
        for _ in range(32):
            reversed_n = (reversed_n << 1) | (n & 1)
            n >>= 1
        return reversed_n
""",
        "plain": "Treat n as an unsigned 32-bit word and return the integer you get by reversing those 32 bits. Leading zeros in n become trailing zeros in the result, so the output is still a 32-bit value, not a 'trimmed' reverse.",
        "pattern": "Fixed-width bit reversal. The loop bound is the word size 32, not 'until n is zero'. Each iteration takes n's current least bit and appends it onto the low end of the accumulator via a left shift plus OR. After 32 steps the accumulator holds the reversed word.",
        "brute": "Build a 32-character bit string, reverse the string, and parse it as binary. Correct but heavier than necessary and easy to drop padding zeros.",
        "brute_complexity": ("O(1)", "O(1)"),
        "optimal": "Start reversed_n at 0. Repeat 32 times: shift reversed_n left by one, OR in (n & 1), then shift n right by one. The first bit pulled from n lands in the high bit of the result after the remaining shifts.",
        "why": "A left shift on the accumulator makes room at bit 0; feeding in n's LSB writes the next reversed bit. Doing this exactly 32 times maps original bit i to result bit (31 - i). Stopping early when n becomes 0 would skip the remaining left shifts and drop the high zeros that must become low zeros in a 32-bit reverse.",
        "walkthrough": "n = 13, which as 32 bits is 0...01101. After 1 step reversed=1, n=6. After 2: reversed=2, n=3. After 3: reversed=5, n=1. After 4: reversed=11, n=0. The next 28 steps only left-shift the accumulator, so the four bits 1101 end at the top: result = 11 << 28 = 2952790016.",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "n = 0, result 0",
            "n = 1, result 2^31",
            "n already a palindrome of 32 bits",
        ],
        "mistakes": [
            "Looping while n instead of a fixed 32 times, which fails for small n that need leading-zero padding",
            "Forgetting that Python ints are not 32-bit; you must still emit a 32-bit reverse, not a 'natural' bit reverse",
            "Using arithmetic on signed interpretation; this problem is unsigned 32-bit",
        ],
        "takeaway": "Bit reverse on a 32-bit word is 32 shifts: pull LSB from the source, append it to the destination, and never stop early.",
    },
    274: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF
        a &= mask
        b &= mask
        while b:
            carry = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = carry
        if a <= max_int:
            return a
        return ~(a ^ mask)
""",
        "plain": "Return a + b without using the + or - operators. The integers behave as 32-bit two's-complement values, including negatives. Python's unlimited ints do not wrap, so you have to simulate a 32-bit adder yourself.",
        "pattern": "Bitwise half-adder loop. XOR is the sum without carry; AND shifted left by one is the carry. Repeat until carry is zero. Search space is the 32 bit positions a carry can travel. In Python you must `& 0xFFFFFFFF` on every assignment so infinite sign-extension 1s cannot keep the carry alive forever, then convert a high-bit-set result back to a Python negative with `~(a ^ mask)`.",
        "brute": "If the language allowed it you would just write a + b. Here a forbidden-operator workaround like `sum((a, b))` dodges the lesson. The honest brute is adding bit by bit with an explicit carry variable from bit 0 to bit 31.",
        "brute_complexity": ("O(1)", "O(1)"),
        "optimal": "Mask a and b into 32-bit unsigned form. While the carry word b is nonzero: new carry is ((a & b) << 1) masked, new sum bits are (a ^ b) masked, then copy those into a and b. When b is 0, a holds the 32-bit two's-complement result as an unsigned integer. If a <= 0x7FFFFFFF it is a non-negative Python int; otherwise recover the negative value with `~(a ^ 0xFFFFFFFF)`, which sign-extends bit 31 into Python's infinite-width representation.",
        "why": "At each bit, XOR writes 1 when the incoming bits differ, which is addition without carry. Carry into the next bit exists when both bits were 1, hence (a & b) << 1. Masking after every step truncates to 32 bits so a carry out of bit 31 disappears instead of shifting forever. A result with bit 31 set is a 32-bit negative; XOR with the mask flips those 32 bits and `~` in Python then yields the correct negative (e.g. 0xFFFFFFFE becomes -2).",
        "walkthrough": "a=5 (101), b=3 (011). Mask leaves them unchanged. carry=(101&011)<<1=010, a=101^011=110, b=010. Next: carry=(110&010)<<1=100, a=110^010=100, b=100. Next: carry=(100&100)<<1=1000, masked to 0 if we only had 3 bits; with 32 bits carry=8, a=0, b=8. Next: a=8, b=0. 8 <= max_int, return 8. For 1 + (-1): b masks to 0xFFFFFFFF. The carry walks left through all 32 ones until a becomes 0 and the carry shifts out of bit 31. a=0, return 0. For -2 as a final unsigned word 0xFFFFFFFE: 0xFFFFFFFE > max_int, ~(0xFFFFFFFE ^ 0xFFFFFFFF) = ~1 = -2.",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "One operand is 0, the loop never runs; still mask a so a negative a is converted back correctly",
            "Both negative, e.g. -1 + -1 = -2",
            "Overflow of 32-bit two's complement (result still reported in 32 bits, then converted)",
        ],
        "mistakes": [
            "Omitting the 32-bit mask in Python — `while b` on negatives never terminates because sign bits are infinite",
            "Returning the masked unsigned value when bit 31 is set (you get a huge positive instead of a negative)",
            "Using `~a & mask` instead of `~(a ^ mask)` and getting off-by-one negatives",
            "Forgetting to mask the shifted carry, which can set bit 32 and break the loop condition",
        ],
        "takeaway": "XOR + masked carry simulates 32-bit addition; Python still needs a mask to bound the word and a `~(a ^ mask)` conversion to re-enter negative ints.",
        "alternatives": "You can write `return a if a <= 0x7FFFFFFF else a - 0x100000000` instead of the `~` form; both map unsigned 32-bit values with the high bit set onto Python negatives.",
    },
    275: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def reverse(self, x: int) -> int:
        int_max = 2**31 - 1
        sign = 1 if x >= 0 else -1
        n = abs(x)
        reversed_n = 0
        while n:
            digit = n % 10
            n //= 10
            if reversed_n > int_max // 10 or (
                reversed_n == int_max // 10 and digit > int_max % 10
            ):
                return 0
            reversed_n = reversed_n * 10 + digit
        return sign * reversed_n
""",
        "plain": "Reverse the decimal digits of a 32-bit signed integer. If the reversed value would fall outside [-2^31, 2^31 - 1], return 0 instead of wrapping.",
        "pattern": "Digit pop and push with a pre-multiply overflow check. Repeatedly take n % 10 and peel n //= 10. Before `reversed = reversed * 10 + digit`, ask whether that multiply can exceed 2^31 - 1. That check is the interview point: in a language with 32-bit ints you cannot multiply first and inspect later.",
        "brute": "Convert to a string, reverse the characters, parse back, and range-check. Easy, but it hides the overflow logic and uses extra memory.",
        "brute_complexity": ("O(d) where d is the digit count", "O(d)"),
        "optimal": "Remember the sign, work with abs(x). Pop digits from the right. If reversed_n > INT_MAX // 10, the next *10 already overflows. If reversed_n equals INT_MAX // 10, the next digit may not exceed INT_MAX % 10 (which is 7). Only then do reversed_n = reversed_n * 10 + digit. Re-apply the sign. Inputs whose reverse would be 2^31 are rejected by the INT_MAX check; no valid 32-bit input reverses into INT_MIN except through a magnitude that already fails this test.",
        "why": "A 32-bit signed max is 2147483647. Any prefix larger than 214748364 cannot absorb another digit. The prefix 214748364 can only absorb a last digit 0..7. Checking that before multiplying is the invariant: reversed_n always stays inside 32-bit range, or you abort with 0.",
        "walkthrough": "x = -1203. sign=-1, n=1203. Pop 3 → reversed=3, n=120. Pop 0 → reversed=30, n=12. Pop 2 → reversed=302, n=1. Pop 1 → reversed=3021, n=0. 3021 <= INT_MAX, return -3021. For a value that would reverse past 2147483647, say the accumulator is already 214748364 and the next digit is 8: reversed_n == INT_MAX // 10 and digit > 7, so return 0 before the multiply.",
        "complexity": ("O(d) where d is the digit count", "O(1)"),
        "edges": [
            "x = 0",
            "x ends with zeros, which become leading zeros and vanish",
            "x = INT_MIN, whose abs is not a 32-bit positive (Python is fine; the reverse still overflows)",
        ],
        "mistakes": [
            "Multiplying first and checking the result afterward — illegal in a 32-bit language and misses the interview constraint",
            "Using Python `//` on a negative x without taking abs, which floors instead of truncating toward zero",
            "Forgetting to return 0 on overflow and returning a wrapped value",
        ],
        "takeaway": "Pop digits with % 10, and refuse the next *10 when the accumulator is already past INT_MAX // 10 (or equal with a too-large last digit).",
    },
    276: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0
        if n < 0:
            x = 1.0 / x
            n = -n
        result = 1.0
        while n:
            if n & 1:
                result *= x
            x *= x
            n >>= 1
        return result
""",
        "plain": "Compute x raised to the integer power n. n may be negative, in which case the answer is 1 / x^(-n). Do not multiply x by itself n times.",
        "pattern": "Binary exponentiation (exponentiation by squaring). The exponent's binary bits decide which squared bases contribute. Search space is the bits of |n|. Each step squares x (so the base represents x^(2^k)) and multiplies into the answer when the current bit of n is 1. Negative n is handled up front by inverting x and negating n.",
        "brute": "If n >= 0, multiply 1 by x, n times. If n < 0, compute the positive power and take the reciprocal. O(|n|) multiplications.",
        "brute_complexity": ("O(|n|)", "O(1)"),
        "optimal": "If n is 0, return 1. If n is negative, set x = 1/x and n = -n (Python can negate INT_MIN safely). Then, while n is nonzero: if n is odd, multiply result by the current x; square x; shift n right by one. The current x is always the original base raised to a power of two matching the bit you just consumed.",
        "why": "n = n0*2^0 + n1*2^1 + ... so x^n = product of x^(2^k) over set bits nk. Squaring updates the running x^(2^k). Multiplying when the bit is set includes that factor. Inverting x for negative n uses x^(-k) = (1/x)^k.",
        "walkthrough": "x=3, n=13 (1101b). result=1. n odd → result=3, square x=9, n=6. n even, square x=81, n=3. n odd → result=243, square x=6561, n=1. n odd → result=1594323, n=0. 3^13=1594323. For n=-2, x becomes 1/3, n=2, result=(1/3)^2.",
        "complexity": ("O(log |n|)", "O(1)"),
        "edges": [
            "n = 0, any x (including 0.0) yields 1",
            "n negative, including n = -2^31 which overflows a 32-bit negate in some languages",
            "x = 1.0 or x = -1.0 with a large |n|",
        ],
        "mistakes": [
            "Integer-dividing the exponent or using ** in a setting that bans it",
            "Forgetting to invert x when n is negative",
            "Recursive squaring without the odd-bit multiply, which computes x^(2^k) instead of x^n",
        ],
        "takeaway": "Walk the bits of the exponent: square the base every step, and multiply into the answer only when the current exponent bit is set.",
        "alternatives": "A recursive form `myPow(x*x, n//2)` with an extra `* x` when n is odd is the same algorithm; watch the negative-n base case so you invert once.",
    },
    277: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        digits = [0] * (m + n)
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                product = (ord(num1[i]) - ord("0")) * (ord(num2[j]) - ord("0"))
                pos = i + j + 1
                total = digits[pos] + product
                digits[pos] = total % 10
                digits[pos - 1] += total // 10
        start = 0
        while start < len(digits) - 1 and digits[start] == 0:
            start += 1
        return "".join(str(d) for d in digits[start:])
""",
        "plain": "Multiply two non-negative integers given as decimal strings and return the product as a string. You may not convert the whole strings to integers; the lengths can be large.",
        "pattern": "Grade-school multiplication into an array of digits. A product of an m-digit and an n-digit number has at most m+n digits. Digit num1[i] times num2[j] contributes to index i+j+1 (and carry into i+j) if you index the output left-to-right. Nested loops from the least significant ends fill that array; a final pass strips leading zeros.",
        "brute": "If the language's int is unlimited (Python), `str(int(num1) * int(num2))` works but is banned in spirit and in many interviews.",
        "brute_complexity": ("O(m*n)", "O(m+n)"),
        "optimal": "Allocate digits[0..m+n-1] = 0. For i from m-1 down to 0 and j from n-1 down to 0, add the single-digit product into digits[i+j+1], then write %10 there and add the carry //10 into digits[i+j]. After all pairs, skip leading zeros (leave one zero if the product is zero, already handled by the early return) and join the remaining digits.",
        "why": "Place value of num1[i] is 10^(m-1-i); of num2[j] is 10^(n-1-j). Their product belongs at 10^((m+n-2)-(i+j)), which is output index i+j after accounting for the extra leading slot, i.e. position i+j+1. Carries propagate one column left, the same as paper multiplication.",
        "walkthrough": "num1='12', num2='34'. digits length 4. i=1,j=1: 2*4=8 → digits=[0,0,0,8]. i=1,j=0: 2*3=6 at pos 1+0+1=2 → [0,0,6,8]. i=0,j=1: 1*4=4 at pos 2 → total 10 → [0,1,0,8]. i=0,j=0: 1*3=3 at pos 1 → total 4 → [0,4,0,8]. Strip leading 0 → '408'. 12*34=408.",
        "complexity": ("O(m*n)", "O(m+n)"),
        "edges": [
            "Either string is '0'",
            "Single-digit operands",
            "Product that needs the full m+n digits (e.g. 99*99=9801)",
        ],
        "mistakes": [
            "Mapping (i, j) onto the wrong output index (off-by-one between i+j and i+j+1)",
            "Forgetting to fold an existing digit at that position into total before % 10",
            "Returning a string with leading zeros, or returning '' for a zero product",
        ],
        "takeaway": "Multiply digit by digit into an m+n slot array: product of indices i and j lands at i+j+1 with carry to i+j.",
    },
    278: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
""",
        "plain": "digits is the decimal representation of a non-negative integer, most significant digit first. Add one to that integer and return the new digit list.",
        "pattern": "Carry propagation from the least significant end. As long as a digit is 9, it becomes 0 and the carry continues left. The first digit smaller than 9 absorbs the +1 and you can stop. If every digit was 9, the result is a 1 followed by n zeros.",
        "brute": "Join the digits into an integer, add one, convert back to a list. Fine for tiny n, not the intended digit-wise lesson.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Scan from the last index toward 0. If digits[i] is not 9, increment it and return the same list. If it is 9, write 0 and keep going. If the loop finishes, every digit overflowed: return [1] concatenated with the all-zero list.",
        "why": "Adding one only disturbs a suffix of nines plus the digit just left of that suffix. All less-significant 9s turn into 0s (the carry), and that next digit increases by 1. A full string of 9s is the special case that grows the length by one.",
        "walkthrough": "digits = [1, 9, 9]. i=2, 9 → write 0. i=1, 9 → write 0. i=0, 1 < 9 → write 2. Return [2, 0, 0]. For [9, 9], both become 0 and the loop ends, so return [1, 0, 0].",
        "complexity": ("O(n)", "O(1) extra, O(n) if a new leading 1 is allocated"),
        "edges": [
            "A single [0] becomes [1]",
            "No 9s, only the last digit changes",
            "All 9s, length grows",
        ],
        "mistakes": [
            "Building the answer from scratch on every call even when you can mutate and return early",
            "Inserting 1 at the front with insert(0, 1) without realizing the rest are already zeros",
            "Stopping after the first 9 instead of continuing the carry",
        ],
        "takeaway": "Plus-one is a carry walk from the right: increment the first non-nine, zero the nines, or prepend 1 if they were all nines.",
    },
    279: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        bits = []
        while i >= 0 or j >= 0 or carry:
            bit_a = int(a[i]) if i >= 0 else 0
            bit_b = int(b[j]) if j >= 0 else 0
            total = bit_a + bit_b + carry
            bits.append(str(total % 2))
            carry = total // 2
            i -= 1
            j -= 1
        return "".join(reversed(bits))
""",
        "plain": "Add two non-negative integers given as binary strings (no leading zeros except the number 0 itself) and return the sum as a binary string.",
        "pattern": "Same addition-with-carry as decimal plus-one, but the radix is 2. Walk both strings from the last character. At each step the sum of two bits plus carry is 0, 1, 2, or 3: write sum % 2 and set carry to sum // 2. Continue until both strings and the carry are exhausted.",
        "brute": "int(a, 2) + int(b, 2) then format as binary. Allowed in Python, but it skips the carry logic interviews want.",
        "brute_complexity": ("O(max(len(a), len(b)))", "O(max(len(a), len(b)))"),
        "optimal": "Two indices at the ends, carry = 0, collect output bits in reverse in a list. While either index is live or carry is 1, add the current bits (0 if a string is exhausted) plus carry, append the low bit, and keep the high bit as carry. Reverse the list at the end (or insert at 0, which is slower).",
        "why": "Binary addition is identical to decimal column addition with base 2. The loop invariant is that all columns strictly right of the current pair have already been written, and carry is the only information still owed to the left.",
        "walkthrough": "a='1011', b='110'. Start i=3,j=2, carry=0. 1+0+0=1, write 1. 1+1+0=2, write 0, carry=1. 0+1+1=2, write 0, carry=1. 1+0+1=2, write 0, carry=1. Strings done, carry=1, write 1. Bits reversed: 1,0,0,0,1 → '10001'. 11+6=17.",
        "complexity": ("O(max(len(a), len(b)))", "O(max(len(a), len(b)))"),
        "edges": [
            "One string is '0'",
            "Different lengths",
            "All ones so a final extra carry creates a new high bit",
        ],
        "mistakes": [
            "Stopping when the shorter string ends and dropping the remaining carry",
            "Using total % 2 as the carry and total // 2 as the bit",
            "Returning the bit list without reversing",
        ],
        "takeaway": "Add binary strings from the right with a 0/1 carry; keep looping while either string or the carry remains.",
    },
    280: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for ch in columnTitle:
            number = number * 26 + (ord(ch) - ord("A") + 1)
        return number
""",
        "plain": "Excel columns are labeled A, B, ..., Z, AA, AB, ... Convert a column title into its 1-based column number (A=1, Z=26, AA=27).",
        "pattern": "Base-26 positional numbering, except digits run from 1 to 26 rather than 0 to 25. Left-to-right Horner's rule: start at 0, for each character do number = number * 26 + (letter_index). Letter_index is ord(ch) - ord('A') + 1.",
        "brute": "You could map length-1 titles, then length-2, and so on with nested loops. Unnecessary once you see it is a base conversion.",
        "brute_complexity": ("O(26^L)", "O(1)"),
        "optimal": "One left-to-right pass. Each new character shifts the previous value one Excel place (multiply by 26) and adds the current letter's 1..26 value.",
        "why": "A title c0 c1 ... c_{L-1} equals c0*26^{L-1} + c1*26^{L-2} + ... + c_{L-1}*26^0 with each ci in 1..26. Horner's method evaluates that polynomial without explicitly computing powers. There is no zero digit, so this is not quite standard base-26, but Horner still holds because the place values are powers of 26.",
        "walkthrough": "columnTitle = 'BY'. 'B' → 2. Then 'Y' → 2*26 + 25 = 77. Check: after Z (26) comes AA (27), so BA is 53, BY is 53+24=77.",
        "complexity": ("O(L)", "O(1)"),
        "edges": [
            "Single letter A and Z",
            "Title that wraps past Z, e.g. AA",
            "Long title near the upper length limit",
        ],
        "mistakes": [
            "Using 0-based letters (ord(ch)-ord('A')) without +1, which maps A to 0 and collapses the system",
            "Treating it as base 26 with a zero digit and trying to skip 'A' as a leading zero",
            "Iterating right-to-left and getting the power off by one",
        ],
        "takeaway": "Excel titles are 1-indexed base-26: Horner from the left with `ord(ch) - ord('A') + 1`.",
        "alternatives": "The inverse problem (number to title) subtracts 1 before % 26 so that 26 maps to Z instead of a phantom digit 0.",
    },
    281: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def trailingZeroes(self, n: int) -> int:
        zeros = 0
        while n > 0:
            n //= 5
            zeros += n
        return zeros
""",
        "plain": "How many trailing zeros does n! have in decimal? You must not compute the factorial; n can be large enough that n! does not fit in a fixed integer type.",
        "pattern": "Count factors of 10 in n!, which means pairs (2, 5). There are always more 2s than 5s, so the answer is the exponent of 5 in n!. That exponent is floor(n/5) + floor(n/25) + floor(n/125) + ... because multiples of 25 contribute an extra 5, multiples of 125 another, and so on.",
        "brute": "Compute n! (or a running product) and count how many times it is divisible by 10. Overflows and is far too slow for large n.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "zeros = 0. While n > 0, set n = n // 5 and add n to zeros. Each division by 5 folds in the next term floor(n / 5^k). Stop when n is 0.",
        "why": "Every fifth integer contributes at least one factor 5. Among those, every 25th contributes a second, every 125th a third, etc. Summing floor(n/5^k) over k >= 1 is exactly the 5-adic valuation of n!. Extra 2s are abundant in the even factors, so they never limit the number of tens.",
        "walkthrough": "n = 26. 26 // 5 = 5, zeros=5 (the multiples 5,10,15,20,25). Then 5 // 5 = 1, zeros=6 (the extra 5 inside 25). Then 1 // 5 = 0. 26! has six trailing zeros, same as 25!, because 26 adds no factor 5.",
        "complexity": ("O(log_5 n)", "O(1)"),
        "edges": [
            "n = 0 or n < 5, no trailing zeros",
            "n exactly a power of 5, which adds a new extra factor",
            "Large n where many powers of 5 nest",
        ],
        "mistakes": [
            "Counting only floor(n/5) and missing 25, 125, ...",
            "Trying to count 2s as well and taking min(2s, 5s) with a buggy 2-count",
            "Computing factorial first",
        ],
        "takeaway": "Trailing zeros of n! equal the number of times 5 divides n!, computed by summing n//5 + n//25 + n//125 + ...",
    },
    282: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
""",
        "plain": "Decide whether a 32-bit integer reads the same forward and backward in decimal. Negative numbers are not palindromes (the minus sign does not mirror). Do not convert the whole number to a string if you can avoid it.",
        "pattern": "Reverse only the second half of the digits and compare. You stop when the reversed half has at least as many digits as what remains of x. For even length, the two halves should be equal; for odd length, the middle digit sits in reversed_half and you drop it with // 10. Negatives and numbers that end in 0 (except 0 itself) can never be palindromes.",
        "brute": "Convert to a string and check s == s[::-1]. Simple, uses extra memory, and is what many people do; the half-reverse is the intended constant-space trick.",
        "brute_complexity": ("O(d)", "O(d)"),
        "optimal": "Reject x < 0. Reject x that end in 0 unless x is 0 (a leading zero cannot exist, so a trailing zero cannot match). Then peel last digits into reversed_half until reversed_half >= x. Equal means even palindrome; x == reversed_half // 10 means odd palindrome (middle digit discarded).",
        "why": "A palindrome's second half is the reverse of its first half. Building that reverse digit by digit from the original's low end reconstructs the first half. The early-zero rule is required: without it, 10 yields reversed_half=1, x=0, and 0 == 1//10 would falsely pass.",
        "walkthrough": "x = 12321. reversed=0. 12321>0 → reversed=1, x=1232. 1232>1 → reversed=12, x=123. 123>12 → reversed=123, x=12. Now 12 <= 123, stop. 12 == 123//10, True. For 1221: stop when x=12, reversed=12, equal. For 1231: stop at x=12, reversed=13, neither equality holds.",
        "complexity": ("O(d)", "O(1)"),
        "edges": [
            "x = 0 is a palindrome",
            "Negative x is false",
            "x = 10, 100, etc. must be false",
        ],
        "mistakes": [
            "Reversing the whole number and overflowing 32-bit (the half reverse also avoids that)",
            "Forgetting the trailing-zero filter, which breaks the odd-length //10 check",
            "Comparing only x == reversed_half and missing odd-length palindromes",
        ],
        "takeaway": "Negatives and trailing zeros (except 0) are not palindromes; reverse the last half of the digits and compare, dropping a middle digit when the length is odd.",
    },
    283: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        if n == 0:
            return
        k %= n

        def reverse(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)
""",
        "plain": "Rotate the array to the right by k steps, in place. The last k elements move to the front, preserving their order. k may be larger than the length.",
        "pattern": "Three reverses. Right rotation by k is: reverse the whole array, reverse the new prefix of length k, reverse the suffix. First reduce k modulo n so you never rotate more than a full turn. This uses O(1) extra memory and a linear number of swaps.",
        "brute": "Pop the last element and insert it at index 0, k times (after k %= n). Correct but O(n) work per step because insert shifts.",
        "brute_complexity": ("O(n*k)", "O(1)"),
        "optimal": "k %= n. Reverse nums[0..n-1], then nums[0..k-1], then nums[k..n-1]. If k is 0 the first reverse is undone by the third, and the middle reverse of an empty span is a no-op.",
        "why": "A right rotation should send the block A (first n-k items) after the block B (last k items): [A|B] → [B|A]. Reversing everything yields [rev(B)|rev(A)]. Reversing each block independently restores B then A. The invariant is that reversal twice is identity, so each block's internal order comes back.",
        "walkthrough": "nums = [1, 2, 3, 4, 5], k = 2. k%=5 stays 2. Reverse all: [5, 4, 3, 2, 1]. Reverse first 2: [4, 5, 3, 2, 1]. Reverse last 3: [4, 5, 1, 2, 3]. That is a right rotation by two.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k is 0 or a multiple of n, array unchanged",
            "k > n, must mod",
            "n = 1",
        ],
        "mistakes": [
            "Forgetting k %= n, then reversing a prefix longer than the array",
            "Reversing only once, or reversing left rotation order (prefix first) when the problem asked for right rotation",
            "Allocating a copy and still claiming O(1) space",
        ],
        "takeaway": "Right rotate in place with k %= n, then reverse all / reverse prefix k / reverse suffix.",
        "alternatives": "An extra array nums[(i+k)%n] = original[i] is O(n) time and O(n) space. Cycle-following along i → (i+k)%n is O(n) time and O(1) space but harder to get right when gcd(k, n) > 1.",
    },
    284: {
        "imports": "from typing import Dict, List, Tuple",
        "helpers": "",
        "code": """class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n

        def gcd(a: int, b: int) -> int:
            a, b = abs(a), abs(b)
            while b:
                a, b = b, a % b
            return a

        best = 1
        for i in range(n):
            slopes: Dict[Tuple[int, int], int] = {}
            duplicates = 0
            local_max = 0
            origin_x, origin_y = points[i]
            for j in range(i + 1, n):
                dx = points[j][0] - origin_x
                dy = points[j][1] - origin_y
                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue
                g = gcd(dx, dy)
                dx //= g
                dy //= g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx = -dx
                    dy = -dy
                key = (dx, dy)
                slopes[key] = slopes.get(key, 0) + 1
                local_max = max(local_max, slopes[key])
            best = max(best, local_max + duplicates + 1)
        return best
""",
        "plain": "Given distinct-or-not points on the plane as integer coordinates, return the size of the largest subset that all lie on a single straight line.",
        "pattern": "Fix an origin point i. Every other point determines a slope from i. Group those points by slope; the largest group plus i (and plus duplicates of i) is the best line through i. Represent a slope as a gcd-reduced pair (dx, dy) with a canonical sign — never as a float. Search space is all pairs (i, j) with j > i. After reducing by gcd, (2, 4) and (-1, -2) become the same key (1, 2). Vertical lines are (0, 1), horizontal (1, 0).",
        "brute": "For every pair of points, count how many others lie on that line by checking the collinearity cross product (x2-x1)*(y-y1) == (y2-y1)*(x-x1). O(n^3), and you must still skip coincident pairs.",
        "brute_complexity": ("O(n^3)", "O(1)"),
        "optimal": "If n <= 2 return n. For each origin i, map reduced slopes of points j > i. Coincident points increment duplicates and do not enter the map. Reduce (dx, dy) by gcd, then flip the pair so dx > 0, or dx == 0 and dy > 0. The best line through i is local_max + duplicates + 1. Take the max over origins. Starting from i and looking only rightward still sees a full line: the leftmost origin on that line counts every later point.",
        "why": "Two points besides the origin are collinear with it iff their direction vectors are scalar multiples. Integer vectors are scalar multiples iff they share the same reduced (dx, dy). Float division (dy/dx) fails because distinct reduced fractions can round to the same double, and vertical lines have undefined slope. gcd plus sign normalization is an exact equivalence class for directions. Duplicates of the origin lie on every line through it, so they add to every candidate rather than forming their own slope.",
        "walkthrough": "points = [[0,0],[1,1],[2,2],[2,0],[0,2]]. Origin (0,0): (1,1)→(1,1); (2,2)→(1,1); (2,0)→(1,0); (0,2)→(0,1). Slope (1,1) has 2 others → 3 points on y=x. Origin (1,1): (2,2)→(1,1); (2,0)→(1,-1); (0,2)→(-1,1) which canonicalizes to (1,-1). Two directions of size 1, plus the earlier origin already recorded the 3-point line. Best stays 3. No four points are collinear here.",
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "Fewer than three points",
            "All points coincident, answer is n",
            "Vertical or horizontal line as the unique maximum",
            "Two segments with nearly equal float slopes that integers still distinguish",
        ],
        "mistakes": [
            "Using dy/dx as a float key — collisions and vertical-division-by-zero",
            "Skipping gcd, so (1,2) and (2,4) look like different lines",
            "Not canonicalizing sign, so (1,1) and (-1,-1) split one line in two",
            "Forgetting coincident points, which belong on every line through the origin",
        ],
        "takeaway": "For each origin, bucket other points by a gcd-reduced, sign-canonical (dx, dy); never hash a floating-point slope.",
    },
    285: {
        "imports": "from typing import Dict, List, Tuple",
        "helpers": "",
        "code": """class DetectSquares:
    def __init__(self) -> None:
        self.counts: Dict[Tuple[int, int], int] = {}

    def add(self, point: List[int]) -> None:
        key = (point[0], point[1])
        self.counts[key] = self.counts.get(key, 0) + 1

    def count(self, point: List[int]) -> int:
        query_x, query_y = point
        total = 0
        for (x, y), freq in self.counts.items():
            if x == query_x or y == query_y:
                continue
            if abs(x - query_x) != abs(y - query_y):
                continue
            total += (
                freq
                * self.counts.get((x, query_y), 0)
                * self.counts.get((query_x, y), 0)
            )
        return total
""",
        "plain": "Maintain a multiset of 2D points and answer queries: given a query point, how many axis-aligned squares exist that use the query as one vertex and three already-added points as the other vertices. The same coordinate may be added more than once; each copy is a distinct vertex choice.",
        "pattern": "Point-count map plus diagonal search. add increments counts[(x, y)]. count treats each stored point (x, y) as a candidate opposite corner of the query (qx, qy). For an axis-aligned square the opposite corner must satisfy |x-qx| == |y-qy| and not share an x or y (side length 0 is rejected). The remaining two corners are then forced: (x, qy) and (qx, y). Multiply the three frequencies (diagonal * those two sides).",
        "brute": "On each query, try every triple of stored points and test whether they form an axis-aligned square with the query. Far too slow once many points exist.",
        "brute_complexity": ("O(1) add / O(n^3) count", "O(n)"),
        "optimal": "Store frequencies in a dict. add is a O(1) increment. count scans every unique stored coordinate as a potential diagonal. Skip points on the same row or column as the query (those cannot be the opposite corner of a positive-area axis-aligned square). Skip pairs whose absolute deltas differ (rhombus that is not a square, or a non-square rectangle). Multiply frequencies of the diagonal and the two implied corners. Duplicate points at one coordinate contribute through the product of counts.",
        "why": "An axis-aligned square is determined by two opposite corners that share neither coordinate and whose Chebyshev/manhattan pairing has equal |dx| and |dy|. Once those two are fixed, the other two vertices are the axis projections. Counting rather than listing points makes repeated locations multiply: if the diagonal cell was added twice there are two choices for that vertex.",
        "walkthrough": "add (3,10), add (11,2), add (3,2), query (11,10). Scan stored points. (3,2) vs query (11,10): |3-11|=8, |2-10|=8, not same row/col. Other corners (3,10) and (11,2) each have count 1. Product 1*1*1=1. One square. If (3,10) had been added twice, the product would be 2. A stored point (11,2) as 'diagonal' fails the equal-delta test against (11,10) because they share x, so it is skipped as a diagonal and only used as a side corner.",
        "complexity": ("O(1) add / O(u) count, u = unique points", "O(u)"),
        "edges": [
            "Query with no stored diagonal of matching side length, answer 0",
            "Multiple copies at one corner, counted by products",
            "Points that form a rectangle that is not a square (|dx| != |dy|)",
            "Query coinciding with a stored point; that point is not a diagonal of a positive-size square with itself",
        ],
        "mistakes": [
            "Allowing the opposite corner to share an x or y, which yields zero-area 'squares'",
            "Counting rotated (diamond) squares; this problem is axis-aligned only",
            "Iterating a list of raw adds without frequencies and overcounting or missing duplicates",
            "Using the query point as if it were already in the map when it was never added",
        ],
        "takeaway": "Index points by frequency; for a query, every stored diagonal with equal |dx| and |dy| determines a unique axis-aligned square whose other two corners are the axis projections.",
    },
}
