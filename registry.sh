# How every action starts (action.yml, uses/action.yml, tell/action.yml): a fresh clone of the registry, in the folder $clone
# and gone into, which can push when $KEY is there. The registry is $REGISTRY, or else the one that these files are from.

# Whatever a job has run can change what its later steps run. So a key beside a repo's own code, and what that installed, is as
# good as given away.
if [ -n "${KEY:-}" ] && [ -n "$(find "${GITHUB_WORKSPACE:?}" -name .git -print -quit)" ]; then
  echo "::error::The registry's key is in a job that has a checkout. Give it a job of its own, which checks nothing out and" \
    "installs nothing, and hand that the files as an artifact."
  exit 1
fi

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
: "${REGISTRY:=$(cd "$here" && python3 -c 'from gen.documents import REGISTRY; print(REGISTRY.repo)')}"

clone=$(mktemp -d)
git clone -q "https://github.com/$REGISTRY" "$clone"
cd "$clone"
git config user.name "type registry"
git config user.email "actions@users.noreply.github.com"

if [ -n "${KEY:-}" ]; then
  ssh=$(mktemp -d)
  trap 'rm -rf "$ssh"' EXIT
  printf '%s\n' "$KEY" > "$ssh/key"
  chmod 600 "$ssh/key"
  # GitHub's own host key, from https://api.github.com/meta
  echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > "$ssh/known_hosts"
  git remote set-url --push origin "git@github.com:$REGISTRY.git"
  export GIT_SSH_COMMAND="ssh -i $ssh/key -o IdentitiesOnly=yes -o UserKnownHostsFile=$ssh/known_hosts"
fi

# The generator is the one on the registry's main, whichever commit a workflow has this action at (or on the branch that the
# pull request says it needs: gen/needed.py). A registry that is only its settings has none, and gets the action's.
export TYPESTRY_HOME=$clone PYTHONPATH=$here
[ ! -d "$clone/gen" ] || PYTHONPATH=$clone
