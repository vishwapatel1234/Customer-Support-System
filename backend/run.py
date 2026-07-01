import uvicorn
import os
import sys

if __name__ == "__main__":
    print("="*60)
    print("STARTING CUSTOMER SUPPORT SERVER (wrapper)")
    print("="*60)
    
    # Ensure we are in the correct directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(current_dir)
    
    try:
        # Programmatic start is often more robust on Windows
        uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info", reload=False)
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"\nServer Error: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
