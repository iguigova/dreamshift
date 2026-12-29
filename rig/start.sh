#!/usr/bin/env bash
# start.sh <checkout> <port> <new folder>: starts that checkout on the port, with its data in the new folder and the
# stand-in Gmail account connected. QA_MAILS names the mails.json that mails.py wrote. Then: load.py <port>
set -euo pipefail
rig=$(cd "$(dirname "$0")" && pwd) tree=$1 port=$2 mails=$(realpath "$QA_MAILS")
mkdir "$3"; h=$(realpath "$3"); mkdir -p "$h"/{data/events,kit/google,cache}
cat > "$h/kit/connectors.json" <<J
{"connectors":{"google-demo":{"recipe":"google","type":"stdio","email":"me@example.com","env":{"USER_GOOGLE_EMAIL":"me@example.com","WORKSPACE_MCP_CREDENTIALS_DIR":"\${TASKDESK_KIT_HOME}/google"}}}}
J
echo '{"token":"fake","expiry":"2999-01-01T00:00:00Z","refresh_token":"r","client_id":"c","token_uri":"https://oauth2.googleapis.com/token"}' > "$h/kit/google/me@example.com.json"
cd "$tree"
exec env -i PATH="$PATH" HOME="$h" XDG_CACHE_HOME="$h/cache" TASKDESK_DATA="$h/data" TASKDESK_KIT_HOME="$h/kit" TASKDESK_PORT="$port" TASKDESK_MOBILE=0 TASKDESK_REPORT_URL=off TASKDESK_INBOX_SYNC=off TASKDESK_CLAUDE="$h/no-claude" QA_MAILS="$mails" node --import "$rig/gmail.mjs" server/index.ts
