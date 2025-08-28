# Meeting Countdown Application Launcher
# PowerShell version of launcher.bat

Function actpy {
    param(
        [string]$EnvName = "venv"
    )
    $cwd = $pwd
    cd ~
    if (Test-Path -Path ".\$EnvName" -PathType Container) {
        & ".\$EnvName\Scripts\activate"
        Write-Host ">>python env $EnvName activated"
    }
    else {
        Write-Host ">> $EnvName does not exist"
    }
    cd $cwd

}


Write-Host "Meeting Countdown Application" -ForegroundColor Cyan
Write-Host "============================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Choose an option:"
Write-Host "1. Launch GUI Application" -ForegroundColor Green
Write-Host "2. Command Line Help" -ForegroundColor Green  
Write-Host "3. Install Dependencies" -ForegroundColor Green
Write-Host "4. Test Alert System" -ForegroundColor Green
Write-Host ""

$choice = Read-Host "Enter your choice (1-4)"
actpy
switch ($choice) {
    "1" {
        Write-Host "Launching GUI application..." -ForegroundColor Yellow
        python meeting_countdown.py
        Read-Host "Press Enter to continue..."
    }
    "2" {
        Write-Host ""
        Write-Host "Command Line Usage:" -ForegroundColor Cyan
        python simple_timer.py
        Write-Host ""
        Read-Host "Press Enter to continue..."
    }
    "3" {
        Write-Host "Installing dependencies..." -ForegroundColor Yellow
        pip install -r requirements.txt
        Write-Host ""
        Write-Host "Installation complete!" -ForegroundColor Green
        Read-Host "Press Enter to continue..."
    }
    "4" {
        Write-Host "Testing alert system..." -ForegroundColor Yellow
        python simple_timer.py add "Test Alert" "in 1 minute" 0
        Write-Host "Test meeting added for 1 minute from now." -ForegroundColor Green
        Write-Host "Run: python simple_timer.py monitor" -ForegroundColor Cyan
        Read-Host "Press Enter to continue..."
    }
    default {
        Write-Host "Invalid choice!" -ForegroundColor Red
        Read-Host "Press Enter to continue..."
    }
}
