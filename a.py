"""
Git (local version control)
GitHub (remote collaboration)

Git :-- Version control System  -- these are the tools that help to track changes in code
    -- it track the all the history of the code -- what are the changes that happen -- like add, delete and update and changes that had happend

Majorly working of the git :-- 1. track the history  2. collaborate with team

git -- tool or software were it work on local system 

Github -- website that allow developer to store and manage their code using Git 
(https://github.com) 

github website developer upload their code and then made changes in the code and if the changes that made in the code locally we can reflect in Github.

  
config -- means configuration -- config used to set or get Git Settings

git config do -- it tells 1.who you are ,2. How Git should behave (editor , branch name)
     
    2.git config --global...  Global --> for all projects
    3.git config ... -- local --> only current project
  
    4.git config --global user.name "Windows"
    ex:--1.git config --global user.name "Windows" 
        git --> git tool
        config --> set a setting 
        --global --> apply for all projects
        user.name --> setting name 
        "Window" --> value 
    5.git config --global user.email "your_email@gmail.com"


🔹 Basic Git Flow (VERY IMPORTANT)
Working Directory → Staging Area → Repository → GitHub
(you write code - you write code - you select code - git save code - code goes online)

working Directory -- the folder on computer where project files live
                     git is not tracking changes automatically 
                    ex: -- main.py
Staging Area -- A temporaray area where you select which changes you want to save 
                you may change many files -- but you want to commit only specific changes 
                ex: -- git add main.py
                        or -- git add . 
Repository(local repo) -- local Database where git permanently stores history 
              what happens here : --
              1. stages changes are saved as a commit 
              each commit has : 
                    1. ID(hash)
                    2. Message 
                    3. timestamp
                    4. Snapshot of file 
              ex: -- git commit -m "Add login functioality"
              
              now here -- changes are safe , you can rollback , compare and view history 
                ex:-- git log

--------------still only on local system (not online) ------------------------------------------------------------

Github -- An online copy of you repo hosted on github 
          (Push local to commit to Github)
         ex:-- git push origin main 
                
        now what happen --
            code is available online 
            team members can pull it 

        ex: -- git pull origin  main 

shortcut of complete flow 
    1. main.py
    2. git add main.py or git add . 
    3. git commit -m "Add functionality"
    4. git push origin main
        and later git pull origin main 

must know command in Git 

1. git init : -- Create a new Git project
2. git status: -- Check file status (modified/ untracked/ stages files)
3. git add file.txt -- move file to staging area
4. git add . -- add all files 
5. git commit -m "message"  -- Saves changes
6. git log -- see commit history 
7. git branch -- check branch 
8. git checkout branch_name -- switch branches
9. git pull -- get latest code from github
10.git push -- upload code to github 
11.git clone repo_url -- download a project 




"""