# Strands Calculator Agent

Calculator agent with human-in-the-loop approval.

## Installation
```bash
pip install -e .

#activating python environment
source venv/bin/activate

# Start server (or) python server/server.py
strands-calc-server

# Run agent  (or) 
strands-calc-agent

#ada credentials (personal use)
ada credentials update --account=065538522907 --provider=conduit --profile=default --role=IibsAdminAccess-DO-NOT-DELETE 