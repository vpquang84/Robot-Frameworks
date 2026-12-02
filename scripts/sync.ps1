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

# ---- 0. Tiền kiểm -----------------------------------------------------------
git -C $Repo rev-parse --git-dir *> $null
if ($LASTEXITCODE -ne 0) { Fail "không phải git repo: $Repo" }

$lfs = git -C $Repo lfs version 2>$null
if ($LASTEXITCODE -ne 0) { Fail "thiếu git-lfs — cài từ https://git-lfs.com trước khi commit file .FCStd" }
Ok "$lfs"

# ---- 1. Không bao giờ commit artefact build ---------------------------------
$bad = git -C $Repo status --porcelain --ignored=no | Select-String -Pattern '^\?\?\s+(build|install|log)/'
if ($bad) { Fail "có thư mục build/install/log chưa bị ignore — kiểm tra .gitignore" }

# ---- 2. Xem sẽ làm gì -------------------------------------------------------
$status = git -C $Repo status --short
if (-not $status) {
    Ok "không có thay đổi để commit"
    # Vẫn phải đẩy nếu đang có commit chưa lên remote (ví dụ commit từ nơi khác).
    if (-not $NoPush) {
        $ahead = @(git -C $Repo log --oneline '@{u}..HEAD' 2>$null)
        if ($ahead.Count -gt 0) {
            Info "có $($ahead.Count) commit chưa push — đang đẩy…"
            git -C $Repo push
            if ($LASTEXITCODE -ne 0) { Fail "push thất bại — kiểm tra đăng nhập và quyền ghi repo" }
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
# Lưu ý: `git lfs track` trả về mảng, và nó in pattern ở dạng chữ thường
# ("*.fcstd") -> phải nối lại và so khớp không phân biệt hoa/thường.
$lfsText = (git -C $Repo lfs track 2>$null) -join "`n"
if ($lfsText -notmatch '(?i)fcstd') {
    Write-Host "CẢNH BÁO: *.FCStd chưa được track bởi LFS — kiểm tra .gitattributes" -ForegroundColor Yellow
}

if ($DryRun) { Ok "DryRun — không commit gì"; exit 0 }

# ---- 3. Commit --------------------------------------------------------------
git -C $Repo add -A
if ($LASTEXITCODE -ne 0) { Fail "git add thất bại" }

if (-not $Message) {
    $Message = "chore: cập nhật dự án $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

git -C $Repo commit -m $Message
if ($LASTEXITCODE -ne 0) { Fail "git commit thất bại" }
Ok "đã commit: $Message"

# ---- 4. Push ----------------------------------------------------------------
if ($NoPush) { Info "bỏ qua push (-NoPush)"; exit 0 }

$hasUpstream = git -C $Repo rev-parse --abbrev-ref --symbolic-full-name '@{u}' 2>$null
if ($LASTEXITCODE -ne 0) {
    Info "chưa có upstream, đẩy nhánh hiện tại lên origin…"
    git -C $Repo push -u origin HEAD
}
else {
    git -C $Repo push
}
if ($LASTEXITCODE -ne 0) { Fail "push thất bại — kiểm tra đăng nhập (Git Credential Manager) và quyền ghi repo" }
Ok "đã push lên origin"
