"""Enforce the requested Taipei evening window for automatic posting."""
import json, os, runpy, sys
from datetime import datetime
from zoneinfo import ZoneInfo

with open(os.environ['GITHUB_EVENT_PATH']) as event_file:
    event = json.load(event_file)
automatic = os.environ.get('GITHUB_EVENT_NAME') == 'schedule' or bool(event.get('inputs', {}).get('scheduled_time'))
now = datetime.now(ZoneInfo('Asia/Taipei'))
if automatic and not 18 <= now.hour < 22:
    print(f'Skipped delayed automatic post at {now.isoformat()}; allowed window is 18:00-22:00 Taipei')
    sys.exit(0)
runpy.run_path(sys.argv[1], run_name='__main__')
