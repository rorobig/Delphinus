import kopf

import kopf

# This runs whenever a new OracleApp CR is created
@kopf.on.create('oracle.example.com', 'v1', 'oracleapps')
def create_oracle_app(spec, patch, **kwargs):
    app_name = spec.get('name', 'unnamed')
    version = spec.get('version', 'latest')

    # Log output (only visible in operator logs)
    print(f"🚀 Creating OracleApp '{app_name}' version {version}")

    # Update the CR's status
    patch.status['phase'] = "Deployed"
    patch.status['message'] = f"OracleApp {app_name} v{version} deployed."

    return {"result": "success"}
