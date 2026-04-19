import marshal
import dis
import sys, os

with open(os.path.join(os.getcwd(),' waiting_game_extracted\\waiting_game.pyc'), 'rb') as f:
    major, minor = sys.version_info[:2]
    if (major, minor) >= (3, 7):f.read(16) # Python 3.7+ → 16 bytes
    elif (major, minor) >= (3, 3):f.read(12) # Python 3.3-3.6 → 12 bytes
    else:f.read(8) # Python 3.0-3.2+ → 8 bytes

try:
    code = marshal.loads(raw)
except ValueError:
    # If 16 bytes doesn't work (older Python versions), try 12 bytes
    print("16-byte header failed, trying 12-byte header...")
    code = marshal.loads(header[12:] + raw)

def show_constants(co, depth=0):
    indent = "  " * depth
    print(f"{indent}Code: {co.co_name}")
    for const in co.co_consts:
        if isinstance(const, str):
            print(f"{indent}  STRING: {repr(const)}")
        elif hasattr(const, 'co_consts'):
            show_constants(const, depth+1)
        elif const is not None and not isinstance(const, (int, float, bool, bytes, tuple, frozenset)):
            print(f"{indent}  CONST: {repr(const)[:100]}")
    for name in co.co_names:
        pass  # skip names for now
    # also check varnames
    for v in co.co_varnames:
        if any(c in v for c in ['flag','Flag','key','Key','secret']):
            print(f"{indent}  VARNAME: {v}")

show_constants(code)

# Also print ALL strings
print("\n\n=== ALL STRINGS IN BYTECODE ===")
def collect_strings(co):
    results = []
    for const in co.co_consts:
        if isinstance(const, str) and len(const) > 2:
            results.append(const)
        elif hasattr(const, 'co_consts'):
            results.extend(collect_strings(const))
    return results

for s in collect_strings(code):
    print(repr(s))
