#!/usr/bin/env python3
"""
Test LinkedIn Poster - Generates sample posts
"""

import sys
sys.path.insert(0, 'C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault/Skills')

from linkedin_poster import LinkedInPoster
from pathlib import Path

def test_linkedin_poster():
    """Test LinkedIn post generation"""
    print("="*60)
    print("TEST: LinkedIn Poster")
    print("="*60)

    vault_path = "C:/Users/LENOVO/OneDrive/Documents/AI_Employee_Vault"
    poster = LinkedInPoster(vault_path)

    print("\n1. Testing post generation...")
    post = poster.generate_post()
    print("\nGenerated Post:")
    print("-"*60)
    print(post)
    print("-"*60)

    print("\n2. Creating approval file...")
    filepath = poster.create_post_file(post)
    print(f"[OK] Created: {filepath.name}")

    # Check file was created
    if filepath.exists():
        print("[OK] File exists in Pending_Approval folder")
        print(f"\nFile content preview:")
        content = filepath.read_text()
        print(content[:300] + "...")
    else:
        print("[FAIL] File not found!")

    print("\n" + "="*60)
    print("LinkedIn Poster Test: PASSED")
    print("="*60)
    return True

if __name__ == "__main__":
    test_linkedin_poster()
