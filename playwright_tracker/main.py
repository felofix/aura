#!/usr/bin/env python3
"""
Simple Playwright Codegen wrapper for tracking user interactions on websites.
"""
import sys
import subprocess
from typing import Optional


def main():
    """Main entry point for the playwright tracker."""
    if len(sys.argv) < 2:
        print("Usage: track-website <url> [options]")
        print("Example: track-website https://example.com")
        print("Example: track-website https://example.com --output=script.py")
        sys.exit(1)
    
    url = sys.argv[1]
    additional_args = sys.argv[2:] if len(sys.argv) > 2 else []
    
    # Build the playwright codegen command
    cmd = ["playwright", "codegen", url] + additional_args
    
    print(f"Starting Playwright Codegen for: {url}")
    print("Interact with the website in the browser that opens.")
    print("The generated code will appear in the Playwright Inspector.")
    print("Press Ctrl+C to stop recording.\n")
    
    try:
        # Run playwright codegen
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running playwright codegen: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nRecording stopped.")


if __name__ == "__main__":
    main()
