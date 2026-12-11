#!/bin/bash
# Deploy the Bloomington Roofing child theme to Kinsta over SFTP.
# Uploads only files that changed since the last successful deploy, and removes
# from the server any theme file that was deleted locally.
#
# Usage:
#   scripts/deploy.sh            upload changed files
#   scripts/deploy.sh --all      upload every file, changed or not
#   scripts/deploy.sh --dry-run  show what would happen, connect to nothing
#   scripts/deploy.sh --list     list the theme folder on the server
#
# Credentials come from .env and are never printed.

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOCAL_REL="wp-content/themes/blocksy-child"
LOCAL="$ROOT/$LOCAL_REL"
# Kinsta's SFTP login lands one level above the site root, which is "public".
REMOTE="${DEPLOY_REMOTE_PATH:-public/$LOCAL_REL}"
MANIFEST="$ROOT/.deploy-manifest"
ENV_FILE="$ROOT/.env"

MODE="changed"
case "${1:-}" in
  "") ;;
  --all) MODE="all" ;;
  --dry-run) MODE="dry" ;;
  --list) MODE="list" ;;
  *) echo "Unknown option: $1"; exit 2 ;;
esac

# Read one key from .env without running the file as code.
get_env() {
  local line
  line="$(grep -m1 "^$1=" "$ENV_FILE" 2>/dev/null || true)"
  line="${line#*=}"
  line="${line%$'\r'}"
  case "$line" in
    \"*\") line="${line#\"}"; line="${line%\"}" ;;
    \'*\') line="${line#\'}"; line="${line%\'}" ;;
  esac
  printf '%s' "$line"
}

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

load_credentials() {
  [ -f "$ENV_FILE" ] || { echo "FAILED: .env file not found."; exit 1; }
  S_HOST="$(get_env SFTP_HOST)"
  S_PORT="$(get_env SFTP_PORT)"
  S_USER="$(get_env SFTP_USER)"
  SFTP_PASS="$(get_env SFTP_PASS)"
  local missing=""
  [ -n "$S_HOST" ] || missing="$missing SFTP_HOST"
  [ -n "$S_PORT" ] || missing="$missing SFTP_PORT"
  [ -n "$S_USER" ] || missing="$missing SFTP_USER"
  [ -n "$SFTP_PASS" ] || missing="$missing SFTP_PASS"
  if [ -n "$missing" ]; then
    echo "FAILED: these .env keys are empty:$missing"
    exit 1
  fi
  export SFTP_PASS
  # Helper that hands the password to sftp. The password stays in memory only.
  cat > "$TMP/askpass" <<'EOF'
#!/bin/sh
case "$1" in
  *assword*) printf '%s\n' "$SFTP_PASS" ;;
  *) exit 1 ;;
esac
EOF
  chmod 700 "$TMP/askpass"
}

# Run a file of sftp commands. Output goes to a log, shown only on failure, masked.
run_sftp() {
  local rc=0
  SSH_ASKPASS="$TMP/askpass" SSH_ASKPASS_REQUIRE=force DISPLAY="${DISPLAY:-:0}" \
    sftp -oBatchMode=no \
         -oStrictHostKeyChecking=accept-new \
         -oPubkeyAuthentication=no \
         -oPreferredAuthentications=password,keyboard-interactive \
         -oNumberOfPasswordPrompts=1 \
         -oConnectTimeout=20 \
         -P "$S_PORT" -b "$1" "$S_USER@$S_HOST" </dev/null >"$TMP/log" 2>&1 || rc=$?
  return $rc
}

masked_log() {
  local text
  text="$(cat "$TMP/log")"
  text="${text//$SFTP_PASS/****}"
  text="${text//$S_HOST/****}"
  text="${text//$S_USER/****}"
  text="${text//$S_PORT/****}"
  # Drop the one-time "added to known hosts" notice and mask the server home folder.
  printf '%s\n' "$text" | grep -v 'Permanently added' | sed -E 's#/www/[^/"]+#/www/****#g'
}

if [ "$MODE" = "list" ]; then
  load_credentials
  printf 'ls -1 "%s"\n' "$REMOTE" > "$TMP/batch"
  if run_sftp "$TMP/batch"; then
    echo "On the server in $REMOTE:"
    grep -v '^sftp>' "$TMP/log" | sed "s|^$REMOTE/||" | sed 's/^/  /' || true
  else
    echo "FAILED: could not list the server folder."
    masked_log | grep -v '^sftp>' || true
    exit 1
  fi
  exit 0
fi

[ -d "$LOCAL" ] || { echo "FAILED: local theme folder not found: $LOCAL_REL"; exit 1; }

# Fingerprint every local theme file: "<sha256>  <path>"
( cd "$LOCAL" && find . -type f ! -name '.DS_Store' ! -name '._*' | sed 's|^\./||' | LC_ALL=C sort |
  while IFS= read -r f; do
    printf '%s  %s\n' "$(shasum -a 256 "$f" | cut -d' ' -f1)" "$f"
  done ) > "$TMP/now"

if [ "$MODE" = "all" ] || [ ! -f "$MANIFEST" ]; then
  : > "$TMP/old"
  [ -f "$MANIFEST" ] && cp "$MANIFEST" "$TMP/prev" || : > "$TMP/prev"
else
  cp "$MANIFEST" "$TMP/old"
  cp "$MANIFEST" "$TMP/prev"
fi

LC_ALL=C sort "$TMP/now" > "$TMP/now.s"
LC_ALL=C sort "$TMP/old" > "$TMP/old.s"
# New or changed files
LC_ALL=C comm -23 "$TMP/now.s" "$TMP/old.s" | cut -c67- | LC_ALL=C sort > "$TMP/uploads"
# Files that existed at last deploy but are gone locally
cut -c67- "$TMP/now" | LC_ALL=C sort > "$TMP/now.paths"
cut -c67- "$TMP/prev" | LC_ALL=C sort > "$TMP/prev.paths"
LC_ALL=C comm -13 "$TMP/now.paths" "$TMP/prev.paths" > "$TMP/removals"

N_UP=$(grep -c . "$TMP/uploads" || true)
N_RM=$(grep -c . "$TMP/removals" || true)

if [ "$N_UP" -eq 0 ] && [ "$N_RM" -eq 0 ]; then
  echo "Nothing changed. 0 files uploaded."
  exit 0
fi

if [ "$MODE" = "dry" ]; then
  while IFS= read -r f; do [ -n "$f" ] && echo "would upload  $f"; done < "$TMP/uploads"
  while IFS= read -r f; do [ -n "$f" ] && echo "would remove  $f"; done < "$TMP/removals"
  echo "Dry run: $N_UP to upload, $N_RM to remove. Nothing was sent."
  exit 0
fi

load_credentials

# Build the list of sftp commands.
{
  printf -- '-mkdir "%s"\n' "$REMOTE"
  # Every sub-folder needed, parents first.
  while IFS= read -r f; do
    d="$(dirname "$f")"
    while [ "$d" != "." ]; do echo "$d"; d="$(dirname "$d")"; done
  done < "$TMP/uploads" | LC_ALL=C sort -u | while IFS= read -r d; do
    printf -- '-mkdir "%s/%s"\n' "$REMOTE" "$d"
  done
  while IFS= read -r f; do
    [ -n "$f" ] && printf 'put "%s/%s" "%s/%s"\n' "$LOCAL" "$f" "$REMOTE" "$f"
  done < "$TMP/uploads"
  while IFS= read -r f; do
    [ -n "$f" ] && printf -- '-rm "%s/%s"\n' "$REMOTE" "$f"
  done < "$TMP/removals"
} > "$TMP/batch"

if run_sftp "$TMP/batch"; then
  while IFS= read -r f; do [ -n "$f" ] && echo "uploaded  $f"; done < "$TMP/uploads"
  while IFS= read -r f; do [ -n "$f" ] && echo "removed   $f"; done < "$TMP/removals"
  cp "$TMP/now" "$MANIFEST"
  echo "Deploy done: $N_UP uploaded, $N_RM removed."
else
  echo "FAILED: the deploy did not complete. Nothing was recorded as deployed."
  masked_log | grep -v '^sftp>' || true
  exit 1
fi
