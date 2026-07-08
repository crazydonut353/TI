# TI-84 Plus CE Number Theory Tools

def gcd_extended(a, b):
    """
    Returns (gcd, x, y) such that a*x + b*y = gcd
    This handles Euclid's Algorithm and Bezout's Identity.
    """
    if a == 0:
        return b, 0, 1
    
    gcd, x1, y1 = gcd_extended(b % a, a)
    
    x = y1 - (b // a) * x1
    y = x1
    
    return gcd, x, y

def solve_diophantine(a, b, c):
    """Solves a*x + b*y = c"""
    gcd, x0, y0 = gcd_extended(a, b)
    
    if c % gcd != 0:
        print("No solution exists")
        print(f"GCD({a},{b})={gcd}, which doesn't divide {c}")
        return None
    
    # Scale up the base solution
    factor = c // gcd
    x = x0 * factor
    y = y0 * factor
    
    print(f"GCD is: {gcd}")
    print(f"Particular Sol: x = {x}, y = {y}")
    print(f"General: x = {x} + ({b//gcd})k")
    print(f"         y = {y} - ({a//gcd})k")
    return x, y

def mod_inverse(a, m):
    """Finds x such that (a * x) % m == 1"""
    gcd, x, y = gcd_extended(a, m)
    
    if gcd != 1:
        print(f"No inverse! GCD({a},{m}) = {gcd} (must be 1)")
        return None
    else:
        # Ensure the result is positive
        inv = (x % m + m) % m
        print(f"Modular inverse is: {inv}")
        return inv

# --- Menu Interface ---
def main():
    print("--- MENU ---")
    print("1: Euclid's GCD")
    print("2: Diophantine (ax+by=c)")
    print("3: Mod Inverse (a^-1 mod m)")
    choice = int(input("Choice: "))
    
    if choice == 1:
        a = int(input("a: "))
        b = int(input("b: "))
        g, _, _ = gcd_extended(a, b)
        print(f"GCD({a}, {b}) = {g}")
        
    elif choice == 2:
        a = int(input("a: "))
        b = int(input("b: "))
        c = int(input("c: "))
        solve_diophantine(a, b, c)
        
    elif choice == 3:
        a = int(input("a: "))
        m = int(input("mod m: "))
        mod_inverse(a, m)
        
    else:
        print("Invalid choice.")

# Run the program
main()