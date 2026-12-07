Option Explicit
Dim fso, shell, root, pythonw, supervisor
Set fso = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")
root = fso.GetParentFolderName(WScript.ScriptFullName)
pythonw = root & "\venv\Scripts\pythonw.exe"
supervisor = root & "\supervisor.py"
If Not fso.FileExists(pythonw) Then
  MsgBox "Python virtual environment not found: " & pythonw, vbCritical, "RoboWare"
  WScript.Quit 1
End If
If Not fso.FileExists(supervisor) Then
  MsgBox "supervisor.py is missing from the RoboWare folder.", vbCritical, "RoboWare"
  WScript.Quit 1
End If
shell.CurrentDirectory = root
shell.Run Chr(34) & pythonw & Chr(34) & " " & Chr(34) & supervisor & Chr(34), 0, False
