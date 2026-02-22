"""
ls ((list) see what’s inside a folder) -- diplays all files and folders in current location 
linux/git bash          window cmd
ls                        dir
cd                        cd
pwd                       cd
clear                     cls 


cd "C:\Users\Rohit Kumar\OneDrive\Desktop\gitNotes"
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/rohitkumar72/GitNotes
git branch -M main
git push -u origin main

🔁 What you do EVERY TIME (4 commands only)
1. Go inside your project folder
	cd path/to/gitNotes
2. Check what changed
	git status -- You’ll see something like:
	Untracked files:
	q21_loops.py
3. Add new / changed files
	git add .
4. Commit with message
	git commit -m "Added solutions for Python questions 21–25"

5️. Push to GitHub
	git push

git remote -v shows which GitHub repository your local project is connected to.
git → Git tool
remote → remote (online) repo
-v → verbose (show full details)

ex: -- origin  https://github.com/username/python-100.git (fetch)
	   origin  https://github.com/username/python-100.git (push)

"""