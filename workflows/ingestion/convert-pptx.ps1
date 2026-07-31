# Converts .pptx sources to PDF under source-materials/converted/.
# Recurses into subfolders and mirrors the relative folder structure in the output, so
# compendium decks land at converted/<domain>/<name>.pdf rather than colliding in one flat dir.
# Requires desktop PowerPoint (COM). Skips files whose PDF already exists and is newer.
#
# Usage:
#   powershell -File workflows/ingestion/convert-pptx.ps1
#   powershell -File workflows/ingestion/convert-pptx.ps1 -SrcDir "Case Competition PPT\Compendium - Case Comp PPTs" -OutDir "source-materials\converted\compendium"
param(
    [string]$SrcDir,
    [string]$OutDir
)

$repo = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
if (-not $SrcDir) { $SrcDir = Join-Path $repo "Case Competition PPT" }
elseif (-not [System.IO.Path]::IsPathRooted($SrcDir)) { $SrcDir = Join-Path $repo $SrcDir }
if (-not $OutDir) { $OutDir = Join-Path $repo "source-materials\converted" }
elseif (-not [System.IO.Path]::IsPathRooted($OutDir)) { $OutDir = Join-Path $repo $OutDir }

New-Item -ItemType Directory -Force $OutDir | Out-Null

$pptxFiles = Get-ChildItem -Path $SrcDir -Filter *.pptx -Recurse |
    Where-Object { $_.Length -gt 0 -and $_.Name -notlike '~$*' }
if (-not $pptxFiles) { Write-Output "No PPTX files found under $SrcDir"; exit 0 }

Write-Output "Source : $SrcDir"
Write-Output "Output : $OutDir"
Write-Output "Found  : $($pptxFiles.Count) pptx"
Write-Output ""

$ppt = New-Object -ComObject PowerPoint.Application
$msoTrue = -1; $msoFalse = 0; $ppSaveAsPDF = 32; $ppAlertsNone = 1
$ppt.DisplayAlerts = $ppAlertsNone
$converted = 0; $skipped = 0; $failed = 0
try {
    foreach ($f in $pptxFiles) {
        # mirror the path relative to SrcDir
        $rel = $f.FullName.Substring($SrcDir.TrimEnd('\').Length).TrimStart('\')
        $relDir = Split-Path $rel -Parent
        $destDir = if ($relDir) { Join-Path $OutDir $relDir } else { $OutDir }
        New-Item -ItemType Directory -Force $destDir | Out-Null
        $outPath = Join-Path $destDir ($f.BaseName + ".pdf")

        if ((Test-Path $outPath) -and ((Get-Item $outPath).LastWriteTime -gt $f.LastWriteTime)) {
            Write-Output "SKIP (up to date): $rel"
            $skipped++
            continue
        }
        $sizeMB = [math]::Round($f.Length / 1MB, 1)
        Write-Output "CONVERT: $rel  ($sizeMB MB)"
        try {
            $pres = $ppt.Presentations.Open($f.FullName, $msoTrue, $msoFalse, $msoFalse)
            try {
                $pres.SaveAs($outPath, $ppSaveAsPDF)
                Write-Output "  -> $outPath ($($pres.Slides.Count) slides)"
                $converted++
            } finally {
                $pres.Close()
            }
        } catch {
            Write-Output "  FAILED: $($_.Exception.Message)"
            $failed++
        }
    }
} finally {
    $ppt.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
}
Write-Output ""
Write-Output "converted: $converted  skipped: $skipped  failed: $failed"
