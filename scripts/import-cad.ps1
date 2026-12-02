# =============================================================================
# import-cad.ps1 — đưa thiết kế VibeCAD (và mesh vừa export) vào repo.
#
# Ví dụ:
#   .\scripts\import-cad.ps1
#       -> lấy .FCStd MỚI NHẤT trong D:\VibeCAD-workspace, chép vào
#          cad\vibecad\claw_robot.FCStd, bản cũ đưa vào archive\ theo ngày.
#
#   .\scripts\import-cad.ps1 -MeshesFrom "D:\VibeCAD-workspace\export"
#       -> thêm: chép *.stl vào ros2_ws\src\claw_robot_description\meshes
#
#   .\scripts\import-cad.ps1 -CadFile "D:\...\Final2.FCStd" -MeshesFrom "...\export"
# =============================================================================
[CmdletBinding()]
param(
    [string]$Repo      = (Split-Path -Parent $PSScriptRoot),
    [string]$SourceDir = "D:\VibeCAD-workspace",
    [string]$CadFile,
    [string]$MeshesFrom,
    [switch]$KeepArchive = $true
)

$ErrorActionPreference = 'Stop'

$cadDir   = Join-Path $Repo 'cad\vibecad'
$archDir  = Join-Path $cadDir 'archive'
$meshDir  = Join-Path $Repo 'ros2_ws\src\claw_robot_description\meshes'
$canonical = Join-Path $cadDir 'claw_robot.FCStd'

New-Item -ItemType Directory -Force -Path $cadDir, $archDir, $meshDir | Out-Null

# ---- 1. Xác định file thiết kế nguồn -----------------------------------------
if (-not $CadFile) {
    $candidate = Get-ChildItem -Path $SourceDir -Recurse -File -Filter *.FCStd -ErrorAction SilentlyContinue |
                 Where-Object { $_.Name -notmatch '_temp' } |
                 Sort-Object LastWriteTime -Descending |
                 Select-Object -First 1
    if (-not $candidate) { throw "Không tìm thấy .FCStd nào trong $SourceDir" }
    $CadFile = $candidate.FullName
}
if (-not (Test-Path $CadFile)) { throw "Không thấy file CAD: $CadFile" }
$src = Get-Item $CadFile
Write-Host "Nguồn CAD : $($src.FullName)" -ForegroundColor Cyan
Write-Host "           $([math]::Round($src.Length/1MB,2)) MB, sửa lần cuối $($src.LastWriteTime)" -ForegroundColor DarkGray

# ---- 2. Archive bản đang dùng (nếu nội dung khác) ----------------------------
if (Test-Path $canonical) {
    $old = Get-Item $canonical
    if ($old.Length -ne $src.Length -or (Get-FileHash $old.FullName).Hash -ne (Get-FileHash $src.FullName).Hash) {
        if ($KeepArchive) {
            $stamp = $old.LastWriteTime.ToString('yyyyMMdd-HHmm')
            $archTarget = Join-Path $archDir "claw_robot-$stamp.FCStd"
            Copy-Item $old.FullName $archTarget -Force
            Write-Host "Archive   : cad\vibecad\archive\$([System.IO.Path]::GetFileName($archTarget))" -ForegroundColor DarkGray
        }
    }
    else {
        Write-Host "Nội dung không đổi — không cần archive." -ForegroundColor DarkGray
    }
}

# ---- 3. Cập nhật file thiết kế chuẩn ----------------------------------------
Copy-Item $src.FullName $canonical -Force
Write-Host "Cập nhật  : cad\vibecad\claw_robot.FCStd" -ForegroundColor Green

# ---- 4. Đồng bộ mesh đã export ----------------------------------------------
if ($MeshesFrom) {
    if (-not (Test-Path $MeshesFrom)) { throw "Không thấy thư mục mesh: $MeshesFrom" }
    $stls = Get-ChildItem -Path $MeshesFrom -File -Include *.stl,*.STL -Recurse
    if (-not $stls) { throw "Không có file .stl trong $MeshesFrom" }

    $added = 0; $changed = 0; $same = 0
    foreach ($f in $stls) {
        $dest = Join-Path $meshDir $f.Name
        if (-not (Test-Path $dest)) {
            Copy-Item $f.FullName $dest; $added++
        }
        elseif ((Get-FileHash $f.FullName).Hash -ne (Get-FileHash $dest).Hash) {
            Copy-Item $f.FullName $dest -Force; $changed++
        }
        else { $same++ }
    }
    Write-Host "Mesh      : $($stls.Count) file STL — mới $added, đổi $changed, không đổi $same" -ForegroundColor Green

    # Cảnh báo mesh có tên không nằm trong URDF (dấu hiệu export sai tên)
    $xacro = Join-Path $Repo 'ros2_ws\src\claw_robot_description\urdf\claw_robot.urdf.xacro'
    if (Test-Path $xacro) {
        $urdfText = Get-Content $xacro -Raw
        $orphans = $stls | Where-Object { $urdfText -notmatch [regex]::Escape($_.Name) }
        if ($orphans) {
            Write-Warning "Mesh không được URDF tham chiếu: $($orphans.Name -join ', ')"
        }
    }
}

# ---- 5. Gợi ý bước tiếp theo ------------------------------------------------
Write-Host ""
Write-Host "Thay đổi đang chờ commit:" -ForegroundColor Cyan
git -C $Repo status --short
Write-Host ""
Write-Host "Tiếp theo:" -ForegroundColor Yellow
Write-Host '    .\scripts\sync.ps1 -Message "cad: <mô tả thay đổi>"'
