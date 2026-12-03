@echo off
git add .
git commit -m "%~1"
git log --oneline -3