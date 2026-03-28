#!/usr/bin/env python3
"""longest_common_sub - Longest common subsequence with diff."""
import argparse

def lcs(a: str, b: str) -> str:
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i-1] == b[j-1]: dp[i][j] = dp[i-1][j-1] + 1
            else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i-1] == b[j-1]: result.append(a[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] > dp[i][j-1]: i -= 1
        else: j -= 1
    return "".join(reversed(result))

def diff(a: str, b: str) -> list:
    common = lcs(a, b)
    ops, ai, bi, ci = [], 0, 0, 0
    for c in common:
        while ai < len(a) and a[ai] != c: ops.append(("- ", a[ai])); ai += 1
        while bi < len(b) and b[bi] != c: ops.append(("+ ", b[bi])); bi += 1
        ops.append(("  ", c)); ai += 1; bi += 1
    while ai < len(a): ops.append(("- ", a[ai])); ai += 1
    while bi < len(b): ops.append(("+ ", b[bi])); bi += 1
    return ops

def main():
    p = argparse.ArgumentParser(description="Longest common subsequence")
    p.add_argument("a"); p.add_argument("b")
    p.add_argument("-d", "--diff", action="store_true")
    args = p.parse_args()
    result = lcs(args.a, args.b)
    print(f"LCS: '{result}' (length {len(result)})")
    if args.diff:
        for op, ch in diff(args.a, args.b):
            print(f"{op}{ch}")

if __name__ == "__main__":
    main()
