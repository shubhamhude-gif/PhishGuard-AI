# PhishGuard AI - Dataset Download Checker
# Quick script to verify all required datasets are downloaded

Write-Host ""
Write-Host "="*70 -ForegroundColor Cyan
Write-Host "PhishGuard AI - Dataset Download Verification" -ForegroundColor Cyan
Write-Host "="*70 -ForegroundColor Cyan
Write-Host ""

$datasets = @(
    @{
        Name = "Mendeley Phishing"
        Path = "data/datasets/urls/raw/mendeley_phishing.csv"
        Type = "File"
        Size = "~3 MB"
    },
    @{
        Name = "PhishTank"
        Path = "data/datasets/urls/raw/phishtank.csv"
        Type = "File"
        Size = "~2 MB"
    },
    @{
        Name = "Tranco Top 1M"
        Path = "data/datasets/urls/raw/tranco_top1m.csv"
        Type = "File"
        Size = "~15 MB"
    },
    @{
        Name = "FlickrLogos-32"
        Path = "data/datasets/logos/raw/FlickrLogos-v2"
        Type = "Directory"
        Size = "~200 MB"
    }
)

$downloadedCount = 0
$missingDatasets = @()

foreach ($dataset in $datasets) {
    $exists = Test-Path $dataset.Path
    
    Write-Host "[$($dataset.Name)]" -ForegroundColor Yellow
    Write-Host "  Expected: $($dataset.Path)" -ForegroundColor Gray
    Write-Host "  Size: $($dataset.Size)" -ForegroundColor Gray
    
    if ($exists) {
        Write-Host "  Status: " -NoNewline -ForegroundColor Gray
        Write-Host "FOUND" -ForegroundColor Green
        
        if ($dataset.Type -eq "File") {
            $sizeMB = [math]::Round((Get-Item $dataset.Path).Length / 1MB, 2)
            Write-Host "  Actual Size: $sizeMB MB" -ForegroundColor Green
        } else {
            # Count items in directory
            $itemCount = (Get-ChildItem -Path $dataset.Path -Recurse -ErrorAction SilentlyContinue | Measure-Object).Count
            Write-Host "  Items: $itemCount" -ForegroundColor Green
        }
        
        $downloadedCount++
    } else {
        Write-Host "  Status: " -NoNewline -ForegroundColor Gray
        Write-Host "NOT FOUND" -ForegroundColor Red
        $missingDatasets += $dataset.Name
    }
    
    Write-Host ""
}

Write-Host "="*70 -ForegroundColor Cyan
Write-Host "Summary: $downloadedCount / $($datasets.Count) datasets downloaded" -ForegroundColor Cyan
Write-Host "="*70 -ForegroundColor Cyan
Write-Host ""

if ($downloadedCount -eq $datasets.Count) {
    Write-Host "SUCCESS: All datasets found!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "  1. Run: python training/prepare_url_dataset.py"
    Write-Host "  2. Run: python training/prepare_logo_dataset.py"
    Write-Host "  3. Run: python training/validate_dataset.py --type all"
    Write-Host ""
} else {
    Write-Host "INCOMPLETE: Missing $($datasets.Count - $downloadedCount) dataset(s)" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Missing datasets:" -ForegroundColor Red
    foreach ($missing in $missingDatasets) {
        Write-Host "  - $missing" -ForegroundColor Red
    }
    Write-Host ""
    Write-Host "Please download the missing datasets and place them in the correct locations."
    Write-Host "See MANUAL_DOWNLOAD_GUIDE.md for detailed instructions."
    Write-Host ""
}

Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
