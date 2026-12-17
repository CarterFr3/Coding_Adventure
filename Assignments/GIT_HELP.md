# Git Help

Only look here if you're stuck. Try working the commands out yourself first.

These are the commands for submitting one problem. Swap in the real names where you see `<...>`.

**1. Start from an up-to-date `main`**

```
git checkout main
git pull
```

**2. Make a new branch for the problem**

```
git checkout -b <branch-name>
```

For example: `git checkout -b problems-003/01-add-or-subtract-one`

**3. Check what you've changed**

```
git status
```

**4. Commit and push**

```
git add <path-to-your-file>
git commit -m "<what you did>"
git push -u origin <branch-name>
```

For example:

```
git add Assignments/problems-003/01_AddOrSubtractOne.py
git commit -m "Solved AddOrSubtractOne"
git push -u origin problems-003/01-add-or-subtract-one
```

**5. Open a pull request**

After you push, GitHub shows a "Compare & pull request" button on the repo page. Click it, make sure the PR is going into `main`, and create it.

**6. Move on to the next problem**

You don't need to wait for the PR to be merged. Go back to step 1: `git checkout main` takes you off the branch so the next problem starts clean.

**7. Fixing review comments**

Switch back to that problem's branch first. If you have unsaved changes on the branch you're on, commit them before you switch.

```
git checkout <branch-name>
```

Make the change, then:

```
git add <path-to-your-file>
git commit -m "<what you fixed>"
git push
```

The PR updates on its own.
