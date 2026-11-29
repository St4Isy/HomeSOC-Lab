#!/usr/bin/python3

import sys
import json
from datetime import datetime, timezone

LOG_FILE = "/var/ossec/logs/active-responses.log"

message = json.loads(sys.stdin.readline())

if message.get("command") == "add":
    alert = message.get("parameters", {}).get("alert", {})

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "action": "HomeSOC response triggered",
        "rule_id": alert.get("rule", {}).get("id"),
        "srcip": alert.get("data", {}).get("srcip"),
        "agent": alert.get("agent", {}).get("name")
    }

    with open(LOG_FILE, "a") as log:
        log.write(json.dumps(record) + "\n")
