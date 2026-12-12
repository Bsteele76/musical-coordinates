$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$utf8 = [System.Text.UTF8Encoding]::new($false, $true)
$begin = '<!-- MC-RESEARCH-V049-START -->'
$end = '<!-- MC-RESEARCH-V049-END -->'
function Read-Exact([string]$path) {
    return $utf8.GetString([System.IO.File]::ReadAllBytes($path))
}
function Insert-Research([string]$text, [string]$block, [string]$anchorPattern) {
    $newline = "`n"
    if ($text.Contains("`r`n")) { $newline = "`r`n" }
    $block = [regex]::Replace($block.TrimEnd(), '\r?\n', $newline)
    $startAt = $text.IndexOf($begin, [StringComparison]::Ordinal)
    $endAt = $text.IndexOf($end, [StringComparison]::Ordinal)
    if ($startAt -ge 0 -or $endAt -ge 0) {
        if ($startAt -lt 0 -or $endAt -lt $startAt -or $text.IndexOf($begin,$startAt+$begin.Length,[StringComparison]::Ordinal) -ge 0 -or $text.IndexOf($end,$endAt+$end.Length,[StringComparison]::Ordinal) -ge 0) { throw 'Existing research markers are incomplete or duplicated. No files changed.' }
        return $text.Substring(0,$startAt) + $block + $text.Substring($endAt+$end.Length)
    }
    $anchor = [regex]::Match($text,$anchorPattern)
    if (-not $anchor.Success) { throw 'Could not identify the expected insertion location. No files changed.' }
    $at = $anchor.Index + $anchor.Length
    return $text.Substring(0,$at) + $newline + $newline + $block + $newline + $newline + $text.Substring($at)
}
try {
    if (-not (Test-Path -LiteralPath (Join-Path $root '.git'))) { throw 'Copy the ZIP contents into the existing GitHub repository before running this updater.' }
    $paths = @('README.md','docs/index.html','docs/research/index.html','docs/research/paper/index.html','docs/research/paper/musical-coordinates-research.pdf','docs/research/mathematics/index.html','docs/research/evidence/index.html','docs/research/proofs/index.html','docs/research/research.css','docs/PLAIN_ENGLISH_THESIS_v0_49.md','docs/CONSOLIDATED_THESIS_v0_49.md','docs/THEOREM_INVENTORY_v0_49.md','docs/QUANTITATIVE_EVIDENCE_v0_49.md','docs/research-v049/index.html','docs/research-v049/plain-english.html','docs/research-v049/thesis.html','docs/research-v049/theorems.html','docs/research-v049/evidence.html','docs/research-v049/research.css','results/theorem_inventory_v0_49.csv','results/source_manifest_v0_49.json','results/consolidation_audit_v0_49.json','results/adversarial_audit_v0_48.csv','MusicalCoordinates/ArchitecturalDominance.lean','MusicalCoordinates/AdversarialAudit.lean','benchmark/consolidation_audit_v0_49.py')
    foreach ($p in $paths) { if (-not (Test-Path -LiteralPath (Join-Path $root $p) -PathType Leaf)) { throw "Required file missing: $p. No existing files changed." } }
    $readmePath = Join-Path $root 'README.md'
    $sitePath = Join-Path $root 'docs/index.html'
    $oldReadme = Read-Exact $readmePath
    $oldSite = Read-Exact $sitePath
    if ($oldReadme -notmatch '(?im)^\uFEFF?[ \t]*#[ \t]+Musical Coordinates[^\r\n]*(?=\r?$)') { throw 'README title did not match the expected project.' }
    if ($oldSite -notmatch '(?i)Musical Coordinates' -or $oldSite -notmatch '(?i)</body\s*>') { throw 'Website file did not match the expected homepage.' }
    $readmeBlock = Read-Exact (Join-Path $PSScriptRoot 'readme-block.md')
    $siteBlock = Read-Exact (Join-Path $PSScriptRoot 'homepage-block.html')
    $readmePattern = '(?im)^\uFEFF?[ \t]*#[ \t]+Musical Coordinates[^\r\n]*(?=\r?$)'
    $sitePattern = '(?i)<body\b[^>]*>'
    # A small self-test validates idempotence and preservation before touching real files.
    $sample = "# Musical Coordinates`r`n`r`nOld section"
    $test = Insert-Research $sample $readmeBlock $readmePattern
    if ((Insert-Research $test $readmeBlock $readmePattern) -cne $test -or -not $test.EndsWith('Old section')) { throw 'Updater self-test failed.' }
    $sampleSite = '<html><head></head><body class="original"><script>let unchanged=1;</script></body></html>'
    $testSite = Insert-Research $sampleSite $siteBlock $sitePattern
    if ((Insert-Research $testSite $siteBlock $sitePattern) -cne $testSite -or -not $testSite.EndsWith('<script>let unchanged=1;</script></body></html>')) { throw 'Website updater self-test failed.' }
    $newReadme = Insert-Research $oldReadme $readmeBlock $readmePattern
    $newSite = Insert-Research $oldSite $siteBlock $sitePattern
    # Only write the two verified target files. Existing text outside the block is retained.
    try {
        if ($newReadme -cne $oldReadme) { [IO.File]::WriteAllBytes($readmePath,$utf8.GetBytes($newReadme)) }
        if ($newSite -cne $oldSite) { [IO.File]::WriteAllBytes($sitePath,$utf8.GetBytes($newSite)) }
    } catch {
        [IO.File]::WriteAllBytes($readmePath,$utf8.GetBytes($oldReadme))
        [IO.File]::WriteAllBytes($sitePath,$utf8.GetBytes($oldSite))
        throw
    }
    Write-Host 'SUCCESS: README and homepage research links updated.' -ForegroundColor Green
    Write-Host 'All previous content outside the marked insertions is preserved.'
    Write-Host 'Review the GitHub Desktop changes, commit and push. No deployment performed by this script.'
    exit 0
} catch {
    Write-Host "UPDATE STOPPED: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
