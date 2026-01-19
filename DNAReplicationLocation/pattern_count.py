def PatternCount(Text, Pattern):
    """
    Count the number of occurrences of Pattern in Text.
    
    This function counts all occurrences of Pattern in Text, including
    overlapping occurrences.
    
    Parameters:
    -----------
    Text : str
        The text string to search in
    Pattern : str
        The pattern string to search for
    
    Returns:
    --------
    int
        The number of occurrences of Pattern in Text
    
    Examples:
    ---------
    >>> PatternCount("GCGCG", "GCG")
    2
    >>> PatternCount("ACTGTACGATGATGTGTGTCAAAG", "TGT")
    4
    """
    count = 0
    pattern_len = len(Pattern)
    text_len = len(Text)
    
    # Slide through the text and check each window
    for i in range(text_len - pattern_len + 1):
        if Text[i:i + pattern_len] == Pattern:
            count += 1
    
    return count
