$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
python -c "import sys; assert sys.version_info >= (3,10)"
if ($LASTEXITCODE -ne 0) { throw 'Требуется Python 3.10+ и команда python в PATH.' }
python -m pip install --user $Root
if ($LASTEXITCODE -ne 0) { throw 'Ошибка установки pip.' }
$Cfg = Join-Path $HOME '.config\tp'
New-Item -ItemType Directory -Force -Path $Cfg | Out-Null
Copy-Item (Join-Path $Root 'shell\tp.ps1') (Join-Path $Cfg 'tp.ps1') -Force
$ProfileDir = Split-Path -Parent $PROFILE
New-Item -ItemType Directory -Force -Path $ProfileDir | Out-Null
if (-not (Test-Path $PROFILE)) { New-Item -ItemType File -Force -Path $PROFILE | Out-Null }
$Line = ". `"$Cfg\tp.ps1`""
if ((Get-Content $PROFILE -ErrorAction SilentlyContinue) -notcontains $Line) { Add-Content $PROFILE "`n$Line" }
Write-Host 'TP установлен. Перезапустите PowerShell или выполните . $PROFILE'

