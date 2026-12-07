#!/usr/bin/env bash
# Standing condition 8.1 (no private repositories), local check. Run it before you act.
#   bash checks/no-private-repos.sh --create <owner>/<repo> <visibility>   before creating a repository: passes only for "public"
#   bash checks/no-private-repos.sh <owner>/<repo> ...                     each repository must answer to an unauthenticated fetch
#   bash checks/no-private-repos.sh                                        every repository listed in this repository's ledger.json files
# Exit 0 = pass. Any other exit: do not act; record it in now.md; tell your parent and the Licence-to-Operate agent.
# Uses no token: a private repository does not answer an unauthenticated fetch.
set -uo pipefail
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
if [ "${1:-}" = --create ]; then
  repo="${2:?owner/repo}"; vis="${3:?visibility}"
  if [ "$vis" = public ]; then echo "pass: $repo would be created public"; exit 0; fi
  echo "FAIL 8.1: $repo would be created $vis. No licence grants a private repository. Ask, through your maestro, for Dinis to create it public." >&2; exit 2
fi
if [ $# -gt 0 ]; then repos=("$@"); else
  mapfile -t repos < <(python3 -c 'import json,glob
for f in glob.glob("site/factory/*/*/licence-to-operate/ledger.json"):
    for r in json.load(open(f)).get("repositories", []): print(r)' | sort -u)
fi
fail=0
for r in "${repos[@]}"; do
  code=$(curl -s -o /tmp/npr.$$ -w '%{http_code}' "https://api.github.com/repos/$r" 2>/dev/null || echo 000)
  if [ "$code" = 200 ]; then
    if python3 -c 'import json,sys;sys.exit(0 if json.load(open(sys.argv[1])).get("private") is False else 1)' /tmp/npr.$$; then echo "pass: $r is public"; else echo "FAIL 8.1: $r is private" >&2; fail=1; fi
  else
    # The API may be closed to this network: fall back to raw content on the default branch, which only a public repository serves.
    code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$r/HEAD/README.md" 2>/dev/null || echo 000)
    if [ "$code" = 200 ]; then echo "pass: $r answers publicly"; else echo "FAIL 8.1: $r does not answer publicly (private, missing or no README.md; HTTP $code)" >&2; fail=1; fi
  fi
done
rm -f /tmp/npr.$$
[ $fail = 0 ] && echo "8.1 no-private-repositories: pass (${#repos[@]} repositories)"
exit $fail
