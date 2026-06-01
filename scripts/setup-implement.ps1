<#
.SYNOPSIS
    Implementation Phase Pre-check Script (PowerShell Version)
.DESCRIPTION
    Checks for repository root, specific branch documentation, task status, 
    and TDD prerequisites before starting implementation.
#>

$ErrorActionPreference = 'Stop'

# --- 基础函数 ---
function Find-RepoRoot {
    $currentDir = Get-Location
    
    while ($currentDir -ne $null) {
        if ((Test-Path "$currentDir\.git") -or (Test-Path "$currentDir\.specify")) {
            return $currentDir.Path
        }
        
        $parentDir = Split-Path -Path $currentDir -Parent
        # 如果父目录为空或与当前目录相同（到达根目录），则停止
        if ([string]::IsNullOrWhiteSpace($parentDir) -or ($parentDir -eq $currentDir.Path)) {
            break
        }
        $currentDir = Get-Item $parentDir
    }
    return $null
}

# --- 1. 路径与环境检查 ---
$RepoRoot = Find-RepoRoot

if (-not $RepoRoot) {
    Write-Error "Error: Not in a valid repository."
    exit 1
}

try {
    $CurrentBranch = git branch --show-current 2>$null
    if (-not $CurrentBranch) { throw "Git branch not found" }
}
catch {
    Write-Error "Error: Failed to determine current git branch."
    exit 1
}

$FeatureDir = Join-Path $RepoRoot "specs\$CurrentBranch"

Write-Host "🔍 Checking implementation prerequisites for branch: $CurrentBranch" -ForegroundColor Cyan

# --- 2. 核心文档检查 ---
$RequiredFiles = @(
    "plan.md:Technical Plan (Required for Project Structure)",
    "blueprint.md:Blueprint Contract (Required for Interfaces)",
    "tasks.md:Atomic Task List (Required for Execution)"
)

$MissingFilesCount = 0

foreach ($entry in $RequiredFiles) {
    # 分割文件名和描述
    $parts = $entry -split ':', 2
    $file = $parts[0]
    $desc = $parts[1]
    
    $targetPath = Join-Path $FeatureDir $file

    if (-not (Test-Path $targetPath -PathType Leaf)) {
        Write-Host "❌ Missing: $file ($desc)" -ForegroundColor Red
        $MissingFilesCount++
    }
    else {
        Write-Host "✅ Found: $file" -ForegroundColor Green
    }
}

if ($MissingFilesCount -gt 0) {
    Write-Host ""
    Write-Host "🛑 Critical documents missing. Implementation cannot start." -ForegroundColor Red
    Write-Host "Please run the previous steps (Plan -> Blueprint -> Tasks) first."
    exit 1
}

# --- 3. 任务状态检查 ---
$TasksFilePath = Join-Path $FeatureDir "tasks.md"
# 读取文件内容，如果文件为空则返回空字符串
$TasksContent = Get-Content $TasksFilePath -Raw -ErrorAction SilentlyContinue
if (-not $TasksContent) { $TasksContent = "" }

# 使用正则计算待办和已完成的任务
$TotalTasks = ([regex]::Matches($TasksContent, "\- \[ \]")).Count
$CompletedTasks = ([regex]::Matches($TasksContent, "\- \[x\]")).Count

if ($TotalTasks -eq 0 -and $CompletedTasks -eq 0) {
    Write-Warning "tasks.md seems to have no tasks defined."
    exit 1
}
elseif ($TotalTasks -eq 0) {
    Write-Host "🎉 All tasks in tasks.md are already marked as completed!" -ForegroundColor Green
    Write-Host ""
    $Confirmation = Read-Host "Do you want to run the verification suite again? (y/n)"
    if ($Confirmation -notmatch '^[Yy]') {
        exit 0
    }
}
else {
    Write-Host "📋 Tasks to implement: $TotalTasks (Completed: $CompletedTasks)" -ForegroundColor Yellow
    Write-Host "   (Mixed Mode: Includes both 'Blueprint-Filling' and 'Greenfield-Creation' tasks)" -ForegroundColor Gray
}

# --- 4. TDD 环境硬门禁 ---
$DetectedTestCommand = $null

if (Test-Path "package.json") {
    $PkgJson = Get-Content "package.json" -Raw
    if ($PkgJson -notmatch '"test"\s*:') {
        Write-Error "TDD Gate Failed: No 'test' script found in package.json."
        exit 1
    }
    $DetectedTestCommand = "npm test"
}
elseif ((Test-Path "pyproject.toml") -or (Test-Path "requirements.txt")) {
    if (-not (Get-Command "pytest" -ErrorAction SilentlyContinue)) {
        Write-Error "TDD Gate Failed: 'pytest' not found in PATH."
        exit 1
    }
    $DetectedTestCommand = "pytest -q"
}
else {
    Write-Error "TDD Gate Failed: No supported test runner detected."
    exit 1
}

$TestFiles = Get-ChildItem $RepoRoot -Recurse -File | Where-Object {
    $_.FullName -match '\\tests\\' -or
    $_.Name -match '^test_.*\.py$' -or
    $_.Name -match '.*\.(spec|test)\.(ts|tsx|js|jsx)$'
}

if (-not $TestFiles -or $TestFiles.Count -eq 0) {
    Write-Error "TDD Gate Failed: No physical test files found in repository. Please run /blueprint first or fix blueprint generation."
    exit 1
}

Write-Host "🧪 TDD gate passed." -ForegroundColor Green
Write-Host "   Test command: $DetectedTestCommand" -ForegroundColor Gray
Write-Host "   Test files found: $($TestFiles.Count)" -ForegroundColor Gray

Write-Host "🚀 Ready for Implementation Phase!" -ForegroundColor Green