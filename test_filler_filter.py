#!/usr/bin/env python3
"""Quick test script to verify filler filter functionality."""

from livekit.agents.voice.filler_filter import is_filler_only, update_ignored_words, get_ignored_words

def test_filler_filter():
    print("Testing Filler Filter...")
    print(f"Default ignored words: {get_ignored_words()}")
    print()
    
    # Test 1: Pure filler
    print("Test 1: Pure fillers")
    assert is_filler_only("umm") == True, "umm should be filler"
    assert is_filler_only("hmm") == True, "hmm should be filler"
    assert is_filler_only("uh") == True, "uh should be filler"
    print("  ✅ Pure fillers detected correctly")
    
    # Test 2: Non-filler
    print("\nTest 2: Non-fillers")
    assert is_filler_only("stop") == False, "stop should NOT be filler"
    assert is_filler_only("wait") == False, "wait should NOT be filler"
    assert is_filler_only("hello") == False, "hello should NOT be filler"
    print("  ✅ Non-fillers detected correctly")
    
    # Test 3: Mixed
    print("\nTest 3: Mixed filler + command")
    assert is_filler_only("umm stop") == False, "umm stop should NOT be filler (contains 'stop')"
    assert is_filler_only("hmm wait") == False, "hmm wait should NOT be filler (contains 'wait')"
    print("  ✅ Mixed transcripts detected correctly")
    
    # Test 4: Low confidence
    print("\nTest 4: Low confidence handling")
    assert is_filler_only("anything", confidence=0.3) == True, "Low confidence should be treated as filler"
    assert is_filler_only("anything", confidence=0.8) == False, "High confidence should NOT be treated as filler"
    print("  ✅ Confidence handling works correctly")
    
    # Test 5: Empty/whitespace
    print("\nTest 5: Empty/whitespace")
    assert is_filler_only("") == True, "Empty string should be filler"
    assert is_filler_only("   ") == True, "Whitespace should be filler"
    print("  ✅ Empty/whitespace handled correctly")
    
    # Test 6: Multiple fillers
    print("\nTest 6: Multiple fillers")
    assert is_filler_only("umm hmm uh") == True, "Multiple fillers should be filler"
    print("  ✅ Multiple fillers detected correctly")
    
    # Test 7: Runtime update
    print("\nTest 7: Runtime word update")
    original_words = get_ignored_words()
    update_ignored_words(["test1", "test2"])
    assert is_filler_only("test1") == True, "Updated word should be filler"
    assert is_filler_only("umm") == False, "Old word should NOT be filler after update"
    update_ignored_words(original_words)  # Restore
    print("  ✅ Runtime update works correctly")
    
    print("\n" + "="*50)
    print("✅ All tests passed!")
    print("="*50)

if __name__ == "__main__":
    test_filler_filter()
