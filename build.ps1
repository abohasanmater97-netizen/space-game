$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
python -m PyInstaller --noconfirm --clean --onefile --windowed --name SpaceGame --icon docs/ship.ico --add-data "docs/cover.jpg:docs" main.py
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
$env:SDL_VIDEODRIVER = "dummy"
$env:SDL_AUDIODRIVER = "dummy"
$env:SDL_RENDER_DRIVER = "software"
$test = Start-Process -FilePath "$PSScriptRoot\dist\SpaceGame.exe" -ArgumentList "--smoke-test" -WindowStyle Hidden -Wait -PassThru
if ($test.ExitCode -ne 0) { throw "Smoke test failed" }
Get-FileHash -Algorithm SHA256 -LiteralPath "$PSScriptRoot\dist\SpaceGame.exe"
