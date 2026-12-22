class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Step 1 & 2: Count character frequencies and sort in ascending order
        counts = sorted(Counter(s).values())
        
        # Step 3: Number of distinct characters to remove
        d = len(counts) - k
        
        if d <= 0:
            return 0
        
        # Step 4: Sum the d smallest frequencies
        return sum(counts[:d])