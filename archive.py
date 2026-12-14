"""Stop deployment if a previously committed exhibit is missing or altered."""
import subprocess,sys
def git(*args):
    return subprocess.check_output(['git',*args],text=True)
changed=git('log','--first-parent','--no-renames','--diff-filter=MDT','--format=','--name-only','--','works/')
for path in sorted(set(changed.splitlines())):
    if not path: continue
    commit=git('log','--first-parent','--no-renames','--diff-filter=A','--format=%H','--',path).splitlines()[-1]
    if git('diff','--name-only',commit,'HEAD','--',path).strip():
        sys.exit(f'Archived file changed: {path}. Restore it from {commit} and use a new work directory.')
