import os
from dulwich.repo import Repo
from dulwich.porcelain import init, add, commit, push

def main():
    print("=== Dulwich Git Push Helper ===")
    
    # 1. Initialize local repository if not exists
    if not os.path.exists(".git"):
        print("Initializing new Git repository...")
        repo = init(".")
    else:
        repo = Repo(".")

    # 2. Add files to index
    files_to_add = ["automate.py", "calibrate.py", "menu.py", "run.bat", "README.md", ".gitignore"]
    print(f"Staging files: {files_to_add}")
    add(repo, paths=files_to_add)

    # 3. Commit changes
    try:
        commit_id = commit(repo, message=b"Initial commit of UI automation script", 
                           author=b"JANGDEAJ <jangdeaj@users.noreply.github.com>",
                           committer=b"JANGDEAJ <jangdeaj@users.noreply.github.com>")
        print(f"Committed successfully! Commit ID: {commit_id.decode()}")
    except Exception as e:
        print(f"Commit status: {e}")

    # 4. Push to remote
    remote_url = "https://github.com/JANGDEAJ/app-automate.git"
    print(f"\nTarget repository: {remote_url}")
    print("Please enter your GitHub credentials (requires a Personal Access Token / PAT):")
    username = input("Username: ").strip()
    token = input("Personal Access Token (PAT): ").strip()

    if not username or not token:
        print("Username and PAT are required to push. Aborting.")
        return

    # Embed credentials in the remote URL for HTTPS auth
    # Format: https://username:token@github.com/JANGDEAJ/app-automate.git
    auth_url = f"https://{username}:{token}@github.com/github.com/JANGDEAJ/app-automate.git"
    # Fix URL format: replace the github.com duplicate if needed
    auth_url = f"https://{username}:{token}@github.com/JANGDEAJ/app-automate.git"

    print("\nPushing to GitHub (main branch)...")
    try:
        # Dulwich porcelain push
        # We try pushing to 'main'
        push(repo, auth_url, refspecs=[b"refs/heads/main:refs/heads/main"])
        print("Pushed successfully to main branch!")
    except Exception as e:
        print(f"Push failed: {e}")
        print("\nTrying to push to master branch instead...")
        try:
            push(repo, auth_url, refspecs=[b"refs/heads/master:refs/heads/master"])
            print("Pushed successfully to master branch!")
        except Exception as e2:
            print(f"Push to master also failed: {e2}")

if __name__ == "__main__":
    main()
