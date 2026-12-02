# =============================================================================
# sync.ps1 — commit + push thay đổi lên GitHub, có kiểm tra an toàn cho LFS.
#
#   .\scripts\sync.ps1 -Message "cad: chỉnh khoảng sáng gầm 20mm"
#   .\scripts\sync.ps1                      # message tự sinh theo thời gian
#   .\scripts\sync.ps1 -NoPush              # chỉ commit, không push
#   .\scripts\sync.ps1 -DryRun              # chỉ xem sẽ commit gì
# =============================================================================
[CmdletBinding()]
param(
    [string]$Repo = (Split-Path -Parent $PSScriptRoot),
    [string]$Message,
    [switch]$NoPush,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'

function Fail($msg) { Write-Host "LỖI: $msg" -ForegroundColor Red; exit 1 }
function Ok($msg)   { Write-Host "OK   : $msg" -ForegroundColor Green }
function Info($msg) { Write-Host "      $msg" -ForegroundColor DarkGray }

# Git ghi tiến độ (push/commit/lfs) ra STDERR. Với $ErrorActionPreference='Stop'
# PowerShell 5.1 coi mỗi dòng stderr của lệnh native là lỗi terminating -> script
# chết giữa đường dù git đã chạy xong (đã xảy ra thật: push thành công nhưng
# script exit 1). Hai helper dưới đây tạm hạ về 'Continue' và tự kiểm tra
# $LASTEXITCODE, là nguồn sự thật duy nhất về thành/bại của git.
function Invoke-Git {
    param([string[]]$GitArgs)
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & git -C $Repo @GitArgs 2>&1 | ForEach-Object {
        if ($_ -is [System.Management.Automation.ErrorRecord]) { Write-Host $_.ToString() }
        else { Write-Host "$_" }
    }
    $rc = $LASTEXITCODE
    $ErrorActionPreference = $prev
    return $rc
}

function Get-Git {
    param([string[]]$GitArgs)
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $out = & git -C $Repo @GitArgs 2>$null
    $rc = $LASTEXITCODE
    $ErrorActionPreference = $prev
    return [pscustomobject]@{ Out = @($out); Code = $rc }
}

# ---- 0. Tiền kiểm -----------------------------------------------------------
if ((Get-Git @('rev-parse', '--git-dir')).Code -ne 0) { Fail "không phải git repo: $Repo" }

$lfs = Get-Git @('lfs', 'version')
if ($lfs.Code -ne 0) { Fail "thiếu git-lfs — cài từ https://git-lfs.com trước khi commit file .FCStd" }
Ok ("{0}" -f $lfs.Out[0])

# ---- 1. Không bao giờ commit artefact build ---------------------------------
$porcelain = (Get-Git @('status', '--porcelain', '--ignored=no')).Out
$bad = $porcelain | Select-String -Pattern '^\?\?\s+(build|install|log)/'
if ($bad) { Fail "có thư mục build/install/log chưa bị ignore — kiểm tra .gitignore" }

# ---- 2. Xem sẽ làm gì -------------------------------------------------------
$status = (Get-Git @('status', '--short')).Out
if (-not $status) {
    Ok "không có thay đổi để commit"
    # Vẫn phải đẩy nếu đang có commit chưa lên remote (ví dụ commit từ nơi khác).
    if (-not $NoPush) {
        $ahead = (Get-Git @('log', '--oneline', '@{u}..HEAD')).Out
        if ($ahead.Count -gt 0) {
            Info "có $($ahead.Count) commit chưa push — đang đẩy…"
            if ((Invoke-Git @('push')) -ne 0) { Fail "push thất bại — kiểm tra đăng nhập và quyền ghi repo" }
            Ok "đã push lên origin"
        }
        else { Info "remote đã đồng bộ" }
    }
    exit 0
}

Write-Host ""
Write-Host "Thay đổi:" -ForegroundColor Cyan
$status | ForEach-Object { Write-Host "  $_" }

# Cảnh báo nếu .FCStd chưa được track bởi LFS.
# `git lfs track` trả về mảng và in pattern ở dạng chữ thường ("*.fcstd")
# -> nối lại rồi so khớp không phân biệt hoa/thường.
$lfsText = ((Get-Git @('lfs', 'track')).Out) -join "`n"
if ($lfsText -notmatch '(?i)fcstd') {
    Write-Host "CẢNH BÁO: *.FCStd chưa được track bởi LFS — kiểm tra .gitattributes" -ForegroundColor Yellow
}

if ($DryRun) { Ok "DryRun — không commit gì"; exit 0 }

# ---- 3. Commit --------------------------------------------------------------
if ((Invoke-Git @('add', '-A')) -ne 0) { Fail "git add thất bại" }

if (-not $Message) {
    $Message = "chore: cập nhật dự án $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

if ((Invoke-Git @('commit', '-m', $Message)) -ne 0) { Fail "git commit thất bại" }
Ok "đã commit: $Message"

# ---- 4. Push ----------------------------------------------------------------
if ($NoPush) { Info "bỏ qua push (-NoPush)"; exit 0 }

$up = Get-Git @('rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}')
if ($up.Code -ne 0) {
    Info "chưa có upstream, đẩy nhánh hiện tại lên origin…"
    if ((Invoke-Git @('push', '-u', 'origin', 'HEAD')) -ne 0) {
        Fail "push thất bại — kiểm tra đăng nhập (Git Credential Manager) và quyền ghi repo"
    }
}
elseif ((Invoke-Git @('push')) -ne 0) {
    Fail "push thất bại — kiểm tra đăng nhập (Git Credential Manager) và quyền ghi repo"
}
Ok "đã push lên origin"
