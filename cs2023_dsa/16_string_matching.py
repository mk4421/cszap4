"""
String Matching Algorithms and Pattern Matching
Boyer-Moore, KMP, Longest Common Subsequence, and Regular Expressions
"""
import re

def naive_string_search(text, pattern):
    """
    Naive string matching - O(nm) where n=text length, m=pattern length
    Checks every possible position
    """
    print(f"Naive search for '{pattern}' in '{text}'")
    
    matches = []
    comparisons = 0
    
    for i in range(len(text) - len(pattern) + 1):
        print(f"  Position {i}: ", end="")
        match = True
        
        for j in range(len(pattern)):
            comparisons += 1
            if text[i + j] != pattern[j]:
                match = False
                print(f"Mismatch at {text[i + j]} != {pattern[j]}")
                break
        
        if match:
            matches.append(i)
            print(f"Match found!")
        
    print(f"  Total comparisons: {comparisons}")
    print(f"  Matches at positions: {matches}")
    return matches

def build_bad_char_table(pattern):
    """Build bad character table for Boyer-Moore algorithm"""
    table = {}
    
    # Initialize all characters to -1
    for i in range(len(pattern)):
        table[pattern[i]] = -1
    
    # Fill actual positions (rightmost occurrence)
    for i in range(len(pattern)):
        table[pattern[i]] = i
    
    return table

def boyer_moore_search(text, pattern):
    """
    Boyer-Moore string matching - O(nm) worst case, O(n/m) best case
    Uses bad character heuristic to skip positions
    """
    print(f"Boyer-Moore search for '{pattern}' in '{text}'")
    
    if not pattern:
        return []
    
    bad_char = build_bad_char_table(pattern)
    print(f"  Bad character table: {bad_char}")
    
    matches = []
    comparisons = 0
    i = 0  # Position in text
    
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1  # Start from end of pattern
        
        print(f"  Position {i}: Comparing from right")
        
        # Compare from right to left
        while j >= 0 and text[i + j] == pattern[j]:
            comparisons += 1
            j -= 1
        
        if j < 0:
            # Match found
            matches.append(i)
            print(f"    Match found at position {i}!")
            i += 1
        else:
            # Mismatch - use bad character heuristic
            comparisons += 1
            mismatched_char = text[i + j]
            print(f"    Mismatch: {mismatched_char} != {pattern[j]}")
            
            # Calculate skip distance
            if mismatched_char in bad_char:
                skip = max(1, j - bad_char[mismatched_char])
            else:
                skip = j + 1
            
            print(f"    Skipping {skip} positions")
            i += skip
    
    print(f"  Total comparisons: {comparisons}")
    print(f"  Matches at positions: {matches}")
    return matches

def compute_lps_array(pattern):
    """
    Compute Longest Proper Prefix which is also Suffix array for KMP
    """
    lps = [0] * len(pattern)
    length = 0  # Length of previous longest prefix suffix
    i = 1
    
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    
    return lps

def kmp_search(text, pattern):
    """
    Knuth-Morris-Pratt string matching - O(n + m)
    Uses preprocessing to avoid redundant comparisons
    """
    print(f"KMP search for '{pattern}' in '{text}'")
    
    if not pattern:
        return []
    
    lps = compute_lps_array(pattern)
    print(f"  LPS array: {lps}")
    
    matches = []
    comparisons = 0
    i = 0  # Index for text
    j = 0  # Index for pattern
    
    while i < len(text):
        comparisons += 1
        
        if text[i] == pattern[j]:
            print(f"  Match at text[{i}] = pattern[{j}] = '{text[i]}'")
            i += 1
            j += 1
        
        if j == len(pattern):
            # Full match found
            match_pos = i - j
            matches.append(match_pos)
            print(f"  Pattern found at position {match_pos}")
            j = lps[j - 1]
        elif i < len(text) and text[i] != pattern[j]:
            print(f"  Mismatch at text[{i}] = '{text[i]}' != pattern[{j}] = '{pattern[j]}'")
            
            if j != 0:
                j = lps[j - 1]
                print(f"    Using LPS: skip to pattern[{j}]")
            else:
                i += 1
    
    print(f"  Total comparisons: {comparisons}")
    print(f"  Matches at positions: {matches}")
    return matches

def longest_common_subsequence(str1, str2):
    """
    Longest Common Subsequence using dynamic programming - O(mn)
    """
    print(f"LCS of '{str1}' and '{str2}'")
    
    m, n = len(str1), len(str2)
    
    # Create DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # Print DP table
    print(f"  DP table:")
    print(f"    {'':>3}", end="")
    for c in str2:
        print(f"{c:>3}", end="")
    print()
    
    for i in range(m + 1):
        if i == 0:
            print(f"    {'':>3}", end="")
        else:
            print(f"  {str1[i-1]:>3}", end="")
        
        for j in range(n + 1):
            print(f"{dp[i][j]:>3}", end="")
        print()
    
    # Reconstruct LCS
    lcs = []
    i, j = m, n
    
    while i > 0 and j > 0:
        if str1[i - 1] == str2[j - 1]:
            lcs.append(str1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    
    lcs.reverse()
    lcs_str = ''.join(lcs)
    
    print(f"  LCS length: {dp[m][n]}")
    print(f"  LCS: '{lcs_str}'")
    return lcs_str, dp[m][n]

def regular_expression_matching():
    """
    Demonstrate regular expression pattern matching
    """
    print("Regular Expression Matching Examples")
    
    text = "The quick brown fox jumps over the lazy dog"
    patterns = [
        (r'fox', "Literal match"),
        (r'[aeiou]', "Any vowel"),
        (r'\b\w{3}\b', "3-letter words"),
        (r'th[ei]', "the or thi"),
        (r'o+', "One or more 'o's"),
        (r'\d+', "Numbers"),
        (r'^The', "Starts with 'The'"),
        (r'dog$', "Ends with 'dog'")
    ]
    
    print(f"Text: '{text}'")
    print()
    
    for pattern, description in patterns:
        matches = list(re.finditer(pattern, text, re.IGNORECASE))
        print(f"Pattern: {pattern:<12} ({description})")
        
        if matches:
            match_info = []
            for match in matches:
                start, end = match.span()
                matched_text = match.group()
                match_info.append(f"'{matched_text}' at {start}-{end}")
            print(f"  Matches: {', '.join(match_info)}")
        else:
            print(f"  No matches found")
        print()

def compare_string_algorithms():
    """Compare different string matching algorithms"""
    print("=== String Matching Algorithm Comparison ===")
    
    algorithms = [
        ("Naive Search", "O(nm)", "Simple implementation", "Always works"),
        ("Boyer-Moore", "O(nm) worst, O(n/m) best", "Good for large alphabets", "Right-to-left scan"),
        ("KMP", "O(n + m)", "Linear time guaranteed", "Preprocessing required"),
        ("Regex", "Varies", "Very flexible patterns", "Built-in optimizations")
    ]
    
    print(f"{'Algorithm':<15} {'Time Complexity':<20} {'Best For':<25} {'Notes'}")
    print("-" * 80)
    for name, complexity, best_for, notes in algorithms:
        print(f"{name:<15} {complexity:<20} {best_for:<25} {notes}")

if __name__ == "__main__":
    text = "ABAAABCDABABCABCABCDAB"
    pattern = "ABCAB"
    
    print("=== String Matching Algorithms ===")
    
    print(f"Text: '{text}'")
    print(f"Pattern: '{pattern}'")
    print()
    
    # Naive search
    print("1. Naive String Search:")
    naive_string_search(text, pattern)
    
    print("\n" + "="*50)
    # Boyer-Moore
    print("2. Boyer-Moore Algorithm:")
    boyer_moore_search(text, pattern)
    
    print("\n" + "="*50)
    # KMP
    print("3. Knuth-Morris-Pratt Algorithm:")
    kmp_search(text, pattern)
    
    print("\n" + "="*50)
    print("=== Longest Common Subsequence ===")
    str1 = "AGGTAB"
    str2 = "GXTXAYB"
    longest_common_subsequence(str1, str2)
    
    print("\n" + "="*50)
    print("=== Regular Expression Matching ===")
    regular_expression_matching()
    
    print("\n" + "="*50)
    compare_string_algorithms()
    
    print("\n=== Applications ===")
    print("String Matching:")
    print("  - Text editors (find/replace)")
    print("  - Web search engines") 
    print("  - DNA sequence analysis")
    print("  - Plagiarism detection")
    print("\nLongest Common Subsequence:")
    print("  - Version control (diff)")
    print("  - Bioinformatics (sequence alignment)")
    print("  - File comparison tools")
    print("\nRegular Expressions:")
    print("  - Input validation")
    print("  - Log file parsing")
    print("  - Data extraction")
