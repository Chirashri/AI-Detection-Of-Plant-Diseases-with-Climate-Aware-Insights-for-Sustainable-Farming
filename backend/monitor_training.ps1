# Monitor training progress
Write-Host "Monitoring training progress..." -ForegroundColor Green
Write-Host "Press Ctrl+C to stop monitoring`n" -ForegroundColor Yellow

while ($true) {
    Clear-Host
    Write-Host "=" * 60 -ForegroundColor Cyan
    Write-Host "Training Status Check - $(Get-Date -Format 'HH:mm:ss')" -ForegroundColor Cyan
    Write-Host "=" * 60 -ForegroundColor Cyan
    Write-Host ""
    
    # Check if training process is running
    $pythonProcs = Get-Process python -ErrorAction SilentlyContinue | Where-Object {$_.Path -like "*venv*"}
    if ($pythonProcs) {
        Write-Host "Training process: RUNNING" -ForegroundColor Green
        foreach ($proc in $pythonProcs) {
            $runtime = (Get-Date) - $proc.StartTime
            Write-Host "  PID: $($proc.Id) | Runtime: $($runtime.ToString('hh\:mm\:ss')) | CPU: $($proc.CPU)s" -ForegroundColor Gray
        }
    } else {
        Write-Host "Training process: NOT RUNNING" -ForegroundColor Red
    }
    
    Write-Host ""
    
    # Check model files
    $models = Get-ChildItem "models\disease_classifier_*.h5" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
    if ($models) {
        Write-Host "Model files found: $($models.Count)" -ForegroundColor Green
        $latest = $models[0]
        $size = [math]::Round($latest.Length / 1MB, 2)
        Write-Host "  Latest: $($latest.Name)" -ForegroundColor Yellow
        Write-Host "  Size: $size MB" -ForegroundColor Yellow
        Write-Host "  Modified: $($latest.LastWriteTime)" -ForegroundColor Yellow
    } else {
        Write-Host "No model files found yet" -ForegroundColor Yellow
    }
    
    Write-Host ""
    Write-Host "Next check in 30 seconds..." -ForegroundColor Gray
    Start-Sleep -Seconds 30
}





