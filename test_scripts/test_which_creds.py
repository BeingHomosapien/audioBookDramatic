#!/usr/bin/env python3
"""
Test script to see which Google Cloud credentials are being used
"""
import os
from google.auth import default

def check_credentials():
    print( "=== Google Cloud Credentials Check ===\n" )

    # Check environment variable
    env_creds = os.environ.get( 'GOOGLE_APPLICATION_CREDENTIALS' )
    print( f"1. GOOGLE_APPLICATION_CREDENTIALS env var:" )
    print( f"   { env_creds if env_creds else '(not set)' }\n" )

    # Get the actual credentials being used
    try:
        credentials, project = default()
        print( f"2. Active credentials being used:" )
        print( f"   Type: { type( credentials ).__name__ }" )
        print( f"   Project: { project }" )

        # Try to get more details
        if hasattr( credentials, 'service_account_email' ):
            print( f"   Service Account: { credentials.service_account_email }" )
        elif hasattr( credentials, '_service_account_email' ):
            print( f"   Service Account: { credentials._service_account_email }" )
        else:
            print( f"   Account: (User credentials from gcloud)" )

        print( "\n3. Credential precedence order (Google uses first available):" )
        print( "   ✓ GOOGLE_APPLICATION_CREDENTIALS (highest priority)" )
        print( "   → Application Default Credentials (gcloud auth)" )
        print( "   → Compute Engine/Cloud Run service account" )
        print( "\n✓ Your app will use the credentials shown in section 2 above." )

    except Exception as e:
        print( f"   Error: { e }" )

if __name__ == "__main__":
    check_credentials()
