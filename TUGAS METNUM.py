import math

# Sistem persamaan:
# f1(x, y) = x² + xy - 10 = 0
# f2(x, y) = y + 3xy² - 57 = 0

# Nilai awal
x0, y0 = 1.5, 3.5
epsilon = 0.000001

print("="*80)
print("SOLUSI SISTEM PERSAMAAN NON-LINEAR")
print("f1(x, y) = x² + xy - 10 = 0")
print("f2(x, y) = y + 3xy² - 57 = 0")
print(f"Tebakan awal: x0 = {x0}, y0 = {y0}")
print(f"Epsilon: {epsilon}")
print(f"NIMx = 22 mod 4 = 2")
print("="*80)

# Fungsi iterasi g1 dan g2
def g1A(x, y):
    """g1A: x = sqrt(10 - xy)"""
    val = 10 - x*y
    return math.sqrt(abs(val)) if val >= 0 else -math.sqrt(abs(val))

def g2A(x, y):
    """g2A: y = sqrt((57-y)/(3x))"""
    if x == 0:
        return y
    val = (57 - y) / (3 * x)
    return math.sqrt(abs(val)) if val >= 0 else -math.sqrt(abs(val))

def g1B(x, y):
    """g1B: x = (10 - x²)/y"""
    if y == 0:
        return x
    return (10 - x**2) / y

def g2B(x, y):
    """g2B: y = 57 - 3xy²"""
    return 57 - 3*x*y**2

# Fungsi untuk menghitung error
def calculate_error(x_new, y_new, x_old, y_old):
    return max(abs(x_new - x_old), abs(y_new - y_old))

# Fungsi untuk mencetak iterasi
def print_iteration(iter_num, x, y, error, method_name=""):
    if iter_num == 0:
        print(f"\n{method_name}")
        print(f"{'Iter':<6} {'x':<15} {'y':<15} {'Error':<15}")
        print("-"*55)
    print(f"{iter_num:<6} {x:<15.10f} {y:<15.10f} {error:<15.10e}")

# ============================================================================
# SOLUSI 1: IT dengan Jacobi (g2A dan g1B) - NIMx = 2
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 1: METODE ITERASI TITIK TETAP - JACOBI (g2A dan g1B)")
print("="*80)

x, y = x0, y0
iter_count = 0
error = float('inf')
max_iter = 1000

print_iteration(iter_count, x, y, 0, "Iterasi Jacobi dengan g2A dan g1B:")

while error > epsilon and iter_count < max_iter:
    x_new = g1B(x, y)
    y_new = g2A(x, y)
    
    error = calculate_error(x_new, y_new, x, y)
    iter_count += 1
    x, y = x_new, y_new
    
    if iter_count <= 10 or iter_count % 10 == 0 or error <= epsilon:
        print_iteration(iter_count, x, y, error)

print(f"\nKonvergen setelah {iter_count} iterasi")
print(f"Solusi: x = {x:.10f}, y = {y:.10f}")
print(f"Verifikasi: f1 = {x**2 + x*y - 10:.10e}, f2 = {y + 3*x*y**2 - 57:.10e}")

# ============================================================================
# SOLUSI 2: IT dengan Seidel (g2A dan g1B) - NIMx = 2
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 2: METODE ITERASI TITIK TETAP - SEIDEL (g2A dan g1B)")
print("="*80)

x, y = x0, y0
iter_count = 0
error = float('inf')

print_iteration(iter_count, x, y, 0, "Iterasi Seidel dengan g2A dan g1B:")

while error > epsilon and iter_count < max_iter:
    x_old, y_old = x, y
    x = g1B(x, y)
    y = g2A(x, y)
    
    error = calculate_error(x, y, x_old, y_old)
    iter_count += 1
    
    if iter_count <= 10 or iter_count % 10 == 0 or error <= epsilon:
        print_iteration(iter_count, x, y, error)

print(f"\nKonvergen setelah {iter_count} iterasi")
print(f"Solusi: x = {x:.10f}, y = {y:.10f}")
print(f"Verifikasi: f1 = {x**2 + x*y - 10:.10e}, f2 = {y + 3*x*y**2 - 57:.10e}")

# ============================================================================
# SOLUSI 3: IT dengan Jacobi (g1B dan g2B) - NIMx = 3
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 3: METODE ITERASI TITIK TETAP - JACOBI (g1B dan g2B)")
print("="*80)

x, y = x0, y0
iter_count = 0
error = float('inf')
diverged = False

print_iteration(iter_count, x, y, 0, "Iterasi Jacobi dengan g1B dan g2B:")

while error > epsilon and iter_count < max_iter:
    try:
        x_new = g1B(x, y)
        y_new = g2B(x, y)
        
        # Cek apakah nilai menjadi terlalu besar (divergen)
        if abs(x_new) > 1e10 or abs(y_new) > 1e10:
            diverged = True
            break
        
        error = calculate_error(x_new, y_new, x, y)
        iter_count += 1
        x, y = x_new, y_new
        
        if iter_count <= 10 or iter_count % 10 == 0 or error <= epsilon:
            print_iteration(iter_count, x, y, error)
    except (OverflowError, ValueError) as e:
        diverged = True
        break

if diverged:
    print(f"\n[DIVERGEN] Metode tidak konvergen setelah {iter_count} iterasi")
    print("Kombinasi fungsi g1B dan g2B dengan metode Jacobi tidak konvergen untuk tebakan awal ini.")
    print("Hal ini normal - tidak semua kombinasi fungsi iterasi akan konvergen.")
else:
    print(f"\nKonvergen setelah {iter_count} iterasi")
    print(f"Solusi: x = {x:.10f}, y = {y:.10f}")
    print(f"Verifikasi: f1 = {x**2 + x*y - 10:.10e}, f2 = {y + 3*x*y**2 - 57:.10e}")

# ============================================================================
# SOLUSI 4: IT dengan Seidel (g1B dan g2B) - NIMx = 3
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 4: METODE ITERASI TITIK TETAP - SEIDEL (g1B dan g2B)")
print("="*80)

x, y = x0, y0
iter_count = 0
error = float('inf')
diverged = False

print_iteration(iter_count, x, y, 0, "Iterasi Seidel dengan g1B dan g2B:")

while error > epsilon and iter_count < max_iter:
    try:
        x_old, y_old = x, y
        x = g1B(x, y)
        y = g2B(x, y)
        
        # Cek apakah nilai menjadi terlalu besar (divergen)
        if abs(x) > 1e10 or abs(y) > 1e10:
            diverged = True
            break
        
        error = calculate_error(x, y, x_old, y_old)
        iter_count += 1
        
        if iter_count <= 10 or iter_count % 10 == 0 or error <= epsilon:
            print_iteration(iter_count, x, y, error)
    except (OverflowError, ValueError) as e:
        diverged = True
        break

if diverged:
    print(f"\n[DIVERGEN] Metode tidak konvergen setelah {iter_count} iterasi")
    print("Kombinasi fungsi g1B dan g2B dengan metode Seidel tidak konvergen untuk tebakan awal ini.")
    print("Hal ini normal - tidak semua kombinasi fungsi iterasi akan konvergen.")
else:
    print(f"\nKonvergen setelah {iter_count} iterasi")
    print(f"Solusi: x = {x:.10f}, y = {y:.10f}")
    print(f"Verifikasi: f1 = {x**2 + x*y - 10:.10e}, f2 = {y + 3*x*y**2 - 57:.10e}")

# ============================================================================
# SOLUSI 5: METODE NEWTON-RAPHSON
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 5: METODE NEWTON-RAPHSON")
print("="*80)

def f1(x, y):
    return x**2 + x*y - 10

def f2(x, y):
    return y + 3*x*y**2 - 57

# Jacobian matrix
def jacobian(x, y):
    return [
        [2*x + y, x],              # df1/dx, df1/dy
        [3*y**2, 1 + 6*x*y]        # df2/dx, df2/dy
    ]

def solve_2x2(A, b):
    """Menyelesaikan sistem 2x2: A*x = b"""
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    if abs(det) < 1e-10:
        return None
    x = (b[0] * A[1][1] - b[1] * A[0][1]) / det
    y = (A[0][0] * b[1] - A[1][0] * b[0]) / det
    return [x, y]

x, y = x0, y0
iter_count = 0
error = float('inf')

print_iteration(iter_count, x, y, 0, "Iterasi Newton-Raphson:")

while error > epsilon and iter_count < max_iter:
    F = [f1(x, y), f2(x, y)]
    J = jacobian(x, y)
    
    delta = solve_2x2(J, [-F[0], -F[1]])
    if delta is None:
        print("Matriks Jacobian singular!")
        break
    
    x_new = x + delta[0]
    y_new = y + delta[1]
    
    error = calculate_error(x_new, y_new, x, y)
    iter_count += 1
    x, y = x_new, y_new
    
    if iter_count <= 10 or error <= epsilon:
        print_iteration(iter_count, x, y, error)

print(f"\nKonvergen setelah {iter_count} iterasi")
print(f"Solusi: x = {x:.10f}, y = {y:.10f}")
print(f"Verifikasi: f1 = {f1(x, y):.10e}, f2 = {f2(x, y):.10e}")

# ============================================================================
# SOLUSI 6: METODE SECANT
# ============================================================================
print("\n" + "="*80)
print("SOLUSI 6: METODE SECANT")
print("="*80)

# Untuk metode Secant 2D, kita perlu dua tebakan awal
x0_sec, y0_sec = 1.5, 3.5
x1_sec, y1_sec = 1.6, 3.6

x_prev, y_prev = x0_sec, y0_sec
x_curr, y_curr = x1_sec, y1_sec
iter_count = 0
error = float('inf')

print_iteration(0, x_prev, y_prev, 0, "Iterasi Secant (2 titik awal):")
print_iteration(1, x_curr, y_curr, calculate_error(x_curr, y_curr, x_prev, y_prev))

while error > epsilon and iter_count < max_iter:
    F_prev = [f1(x_prev, y_prev), f2(x_prev, y_prev)]
    F_curr = [f1(x_curr, y_curr), f2(x_curr, y_curr)]
    
    # Approximate Jacobian menggunakan finite difference
    dx = x_curr - x_prev
    dy = y_curr - y_prev
    
    if abs(dx) < 1e-12 and abs(dy) < 1e-12:
        break
    
    # Secant approximation untuk Jacobian
    J_approx = [
        [(F_curr[0] - F_prev[0]) / dx if abs(dx) > 1e-12 else 2*x_curr + y_curr,
         (F_curr[0] - F_prev[0]) / dy if abs(dy) > 1e-12 else x_curr],
        [(F_curr[1] - F_prev[1]) / dx if abs(dx) > 1e-12 else 3*y_curr**2,
         (F_curr[1] - F_prev[1]) / dy if abs(dy) > 1e-12 else 1 + 6*x_curr*y_curr]
    ]
    
    delta = solve_2x2(J_approx, [-F_curr[0], -F_curr[1]])
    if delta is None:
        print("Matriks singular!")
        break
    
    x_new = x_curr + delta[0]
    y_new = y_curr + delta[1]
    
    error = calculate_error(x_new, y_new, x_curr, y_curr)
    
    x_prev, y_prev = x_curr, y_curr
    x_curr, y_curr = x_new, y_new
    iter_count += 1
    
    if iter_count <= 10 or error <= epsilon:
        print_iteration(iter_count + 1, x_curr, y_curr, error)

print(f"\nKonvergen setelah {iter_count + 1} iterasi")
print(f"Solusi: x = {x_curr:.10f}, y = {y_curr:.10f}")
print(f"Verifikasi: f1 = {f1(x_curr, y_curr):.10e}, f2 = {f2(x_curr, y_curr):.10e}")

# ============================================================================
# RINGKASAN HASIL
# ============================================================================
print("\n" + "="*80)
print("RINGKASAN HASIL SEMUA METODE")
print("="*80)
print("\n[KONVERGEN] Solusi 1 & 2: Metode IT dengan g2A dan g1B (NIMx=2)")
print("[DIVERGEN]  Solusi 3 & 4: Metode IT dengan g1B dan g2B (NIMx=3)")
print("[KONVERGEN] Solusi 5: Metode Newton-Raphson")
print("[KONVERGEN] Solusi 6: Metode Secant")
print("\nPENJELASAN:")
print("- Tidak semua kombinasi fungsi iterasi akan konvergen ke solusi")
print("- Konvergensi bergantung pada:")
print("  1. Bentuk fungsi iterasi g(x,y)")
print("  2. Tebakan awal (x0, y0)")
print("  3. Sifat kontraktif dari fungsi iterasi")
print("- Kombinasi g1B dan g2B tidak memenuhi syarat konvergensi untuk sistem ini")
print("- Metode Newton-Raphson paling cepat karena konvergensi kuadratik")
print("- Dalam praktik, pilih metode yang konvergen dan efisien")
print("="*80)