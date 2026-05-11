#!/usr/bin/env python3
"""
Test script to verify LangFuse connectivity and trace sending
"""
import os
import time
from langfuse import Langfuse

# Print environment
print("=" * 60)
print("ENVIRONMENT VARIABLES")
print("=" * 60)
print(f"LANGFUSE_HOST: {os.getenv('LANGFUSE_HOST')}")
print(f"LANGFUSE_PUBLIC_KEY: {os.getenv('LANGFUSE_PUBLIC_KEY')[:30]}..." if os.getenv('LANGFUSE_PUBLIC_KEY') else "LANGFUSE_PUBLIC_KEY: NOT SET")
print(f"LANGFUSE_SECRET_KEY: {os.getenv('LANGFUSE_SECRET_KEY')[:30]}..." if os.getenv('LANGFUSE_SECRET_KEY') else "LANGFUSE_SECRET_KEY: NOT SET")

# Initialize client
print("\n" + "=" * 60)
print("INITIALIZING LANGFUSE CLIENT")
print("=" * 60)

try:
    langfuse = Langfuse(
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        host=os.getenv("LANGFUSE_HOST")
    )
    print("✓ Client initialized successfully")
except Exception as e:
    print(f"✗ Failed to initialize: {e}")
    exit(1)

# Test trace creation
print("\n" + "=" * 60)
print("CREATING TEST TRACE")
print("=" * 60)

try:
    trace = langfuse.trace(
        name="test-trace",
        user_id="test-user",
        input={"test": "data"}
    )
    print(f"✓ Trace created with ID: {trace.id}")
except Exception as e:
    print(f"✗ Failed to create trace: {e}")
    exit(1)

# Add a span
print("\n" + "=" * 60)
print("CREATING TEST SPAN")
print("=" * 60)

try:
    span = trace.span(name="test-span", input={"span": "input"})
    print(f"✓ Span created")
    span.end(output={"span": "output"})
    print(f"✓ Span ended")
except Exception as e:
    print(f"✗ Failed with span: {e}")
    exit(1)

# Update and flush
print("\n" + "=" * 60)
print("FLUSHING TRACES")
print("=" * 60)

try:
    trace.update(output={"test": "output"})
    print("✓ Trace updated")
    
    print("Waiting for background thread to send...")
    time.sleep(2)
    
    print("Calling flush...")
    langfuse.flush()
    print("✓ Flush completed successfully!")
    
except Exception as e:
    print(f"✗ Error during flush: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("CHECK YOUR LANGFUSE DASHBOARD")
print("=" * 60)
print("Go to http://localhost:3000 and look for trace 'test-trace'")
print("If it appears, everything is working correctly!")
