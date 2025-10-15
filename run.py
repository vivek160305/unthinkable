#!/usr/bin/env python3
"""
Simple script to run the Code Review Assistant application.
This provides an easy way to start the server without complex command line arguments.
"""

import uvicorn
import os
from dotenv import load_dotenv

def main():
    """Main function to run the application"""
    # Load environment variables
    load_dotenv()
    
    # Get configuration from environment variables
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    print(f"Starting Code Review Assistant...")
    print(f"Server will be available at: http://{host}:{port}")
    print(f"Dashboard: http://{host}:{port}")
    print(f"API Documentation: http://{host}:{port}/docs")
    print(f"Debug mode: {debug}")
    
    # Start the server
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info" if debug else "warning"
    )

if __name__ == "__main__":
    main()
