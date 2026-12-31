@echo off
setlocal
pushd "%~dp0..\.." || exit /b 1
python -X utf8 tools\prepare.py "%~1"
if errorlevel 1 goto problem
python -X utf8 tools\play.py --captions
if errorlevel 1 goto problem
popd
exit /b 0
:problem
echo The launcher stopped. Check the English patch setup instructions.
pause
popd
exit /b 1

