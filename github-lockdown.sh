#!/usr/bin/env bash
# github-lockdown.sh - restrict a GitHub repository to its owner and protect the default branch.
#
# Version: 1.0.0
# Changelog:
#   1.0.0  2026-12-17  First version: optional private visibility, collaborator check,
#                      ruleset "protect-default-branch" (no deletion, no force push,
#                      changes by others only via pull request, owner/admins may push).
#
# Usage:
#   ./github-lockdown.sh [--private] [OWNER/REPO]
#
#   --private    also switch the repository to private (only you and invited people can see it)
#   OWNER/REPO   default: bkemmler/clipboard
#
# Requires: gh (GitHub CLI), logged in with a token that has "Administration: read and write"
# for this repository (fine-grained token), or "gh auth login --web".
# Safe to run again: an existing ruleset of the same name is updated, not duplicated.
# Log: github-lockdown.log next to this script.

set -euo pipefail

RULESET="protect-default-branch"
LOG="$(dirname "$(readlink -f "$0")")/github-lockdown.log"
repo="bkemmler/clipboard"
private=false

log() { echo "$(date '+%F %T') $*" | tee -a "$LOG" >&2; }
fail() { log "ERROR: $*"; exit 1; }

for arg in "$@"; do
    case "$arg" in
        --private) private=true ;;
        -h|--help) sed -n '2,20p' "$0"; exit 0 ;;
        */*) repo="$arg" ;;
        *) fail "unknown argument: $arg (see --help)" ;;
    esac
done

command -v gh >/dev/null || fail "gh is not installed (Debian: sudo apt install gh)"
gh auth status >/dev/null 2>&1 || fail "gh is not logged in, run: gh auth login"
me="$(gh api user --jq .login)" || fail "cannot read the logged-in user"
log "Start: repository $repo, user $me, private=$private"

info="$(gh repo view "$repo" --json visibility,viewerPermission --jq '.visibility + " " + .viewerPermission')" \
    || fail "repository $repo not found or no access"
read -r visibility permission <<<"$info"
log "Visibility: $visibility, your permission: $permission"
[ "$permission" = "ADMIN" ] || fail "you need admin rights on $repo (permission is $permission)"

# 1. Visibility
if $private && [ "$visibility" != "PRIVATE" ]; then
    gh repo edit "$repo" --visibility private --accept-visibility-change-consequences \
        || fail "could not make $repo private (token needs Administration: read and write)"
    log "Repository is now private"
elif [ "$visibility" = "PUBLIC" ]; then
    log "Note: repository stays PUBLIC (everyone can read and fork, only people with write access can push)"
fi

# 2. Collaborators: anyone besides the owner with access is reported, not removed
others="$(gh api "repos/$repo/collaborators" --paginate --jq ".[] | select(.login != \"$me\") | .login + \" (\" + .role_name + \")\"")" \
    || fail "could not list collaborators (token needs Administration: read)"
if [ -n "$others" ]; then
    log "WARNING: others have access, remove them on GitHub (Settings > Collaborators) if unwanted:"
    while read -r line; do log "  $line"; done <<<"$others"
else
    log "Collaborators: only $me"
fi
pending="$(gh api "repos/$repo/invitations" --jq '.[].invitee.login')" || pending=""
[ -z "$pending" ] || log "WARNING: open invitations: $pending"

# 3. Ruleset for the default branch. Repository admins (you) bypass it, so your own push works;
#    anyone else needs a pull request that you merge.
body=$(cat <<JSON
{
  "name": "$RULESET",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}],
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false,
      "require_last_push_approval": false,
      "required_review_thread_resolution": false}}
  ]
}
JSON
)
id="$(gh api "repos/$repo/rulesets" --jq ".[] | select(.name == \"$RULESET\") | .id" 2>/dev/null)" || id=""
if [ -n "$id" ]; then
    method=PUT; path="repos/$repo/rulesets/$id"
else
    method=POST; path="repos/$repo/rulesets"
fi
if ! out="$(gh api -X "$method" "$path" --input - <<<"$body" 2>&1)"; then
    log "$out"
    case "$out" in
        *"Upgrade to GitHub Pro"*|*"403"*)
            fail "rulesets on private repositories need GitHub Pro. Without it only you have write access anyway (step 2)." ;;
        *) fail "could not create the ruleset (token needs Administration: read and write)" ;;
    esac
fi
log "Ruleset $RULESET active ($method): default branch cannot be deleted or force-pushed, others only via pull request"
log "Done. Check on GitHub: https://github.com/$repo/settings/rules"
