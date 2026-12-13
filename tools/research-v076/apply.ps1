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
    $paths = @('README.md','docs/index.html','CITATION.cff','docs/research-v068/index.html','MusicalCoordinates/StagedMigration.lean','docs/research/index.html','docs/research/research.css','docs/research/education/index.html','docs/research/education/musical-coordinates-educational-thesis.pdf','docs/research/economics/index.html','docs/research/economics/musical-coordinates-economic-thesis.pdf','docs/research/references/index.html','docs/research/mathematics/index.html','docs/research/mathematics/musical-coordinates-formal-thesis.pdf','docs/research/evidence/representative_workloads_v0_65.json','docs/research/evidence/economic_stakeholders_v0_75.csv','docs/research/evidence/index.html','docs/research/evidence/staged_migration_paths_v0_74.csv','docs/research/evidence/migration_scenarios_v0_69.csv','docs/research/evidence/workflow_totals_v0_60.csv','docs/research/evidence/descriptive_knowledge_v0_64.json','docs/research/evidence/staged_migration_summary_v0_74.json','docs/research/evidence/network_scenarios_v0_70.csv','docs/research/evidence/cohort_scenarios_v0_71.csv','docs/research/evidence/translation_summary_v0_72.json','docs/research/evidence/economic_assessment_v0_75.json','docs/research/evidence/curriculum_inventory_v0_66.csv','docs/research/evidence/harmonic_function_v0_63.json','docs/research/evidence/educational_assessment_v0_67.json','docs/research/evidence/technology_summary_v0_73.json','docs/research/evidence/translation_economics_v0_72.csv','docs/research/evidence/curriculum_rules_v0_66.csv','docs/research/evidence/cohort_economics_v0_71.json','docs/research/evidence/educational_subset_comparison_v0_67.csv','docs/research/evidence/migration_economics_v0_69.json','docs/research/evidence/technology_economics_v0_73.csv','docs/research/evidence/network_compatibility_v0_70.json','docs/research/evidence/intrinsic_assessment_v0_59.json','docs/research/paper/index.html','docs/research/paper/musical-coordinates-research.pdf','docs/research/proofs/index.html','docs/research/proofs/source_manifest_v0_67.json','docs/research/proofs/economic_source_manifest_v0_75.csv','docs/research/proofs/economic_theorem_inventory_v0_75.json','docs/research/proofs/theorem_inventory_v0_75.csv','docs/research/proofs/theorem_inventory_v0_67.csv')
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
