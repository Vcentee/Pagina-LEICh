Set-Location $PSScriptRoot

Write-Host "Sincronizacion automatica LEICh iniciada" -ForegroundColor Cyan
Write-Host "Vigilando: $PSScriptRoot"

while ($true) {
    $cambios = git status --porcelain

    if ($cambios) {
        Write-Host "Cambios detectados..." -ForegroundColor Yellow
        Start-Sleep -Seconds 30

        git add -A

        if ($LASTEXITCODE -eq 0) {
            git commit -m "Actualizacion automatica $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
        }
    }

    $pendientes = git rev-list --count origin/main..HEAD

    if ($LASTEXITCODE -eq 0 -and [int]$pendientes -gt 0) {
        git push origin HEAD:main

        if ($LASTEXITCODE -eq 0) {
            Write-Host "Pagina actualizada correctamente" -ForegroundColor Green
        } else {
            Write-Host "Error de sincronizacion. Se reintentara." -ForegroundColor Red
        }
    }

    Start-Sleep -Seconds 10
}