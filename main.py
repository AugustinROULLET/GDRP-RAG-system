import sys
from pathlib import Path

# add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.pipeline.cli import GDPRCLI

def main():
    cli = GDPRCLI()
    cli.run()

if __name__ == "__main__":
    main()