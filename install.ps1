<#
Installs the Ultimate UI UX skill on Windows. Needs only PowerShell 5.1 or later.
  irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1 | iex
With options:
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1))) -Project
Options: -Project, -Claude, -Agents, -Uninstall
#>
param([switch]$Project, [switch]$Claude, [switch]$Agents, [switch]$Uninstall, [string]$Ref = 'main')

function Install-UltimateUiUx {
    param([bool]$Project, [bool]$Claude, [bool]$Agents, [bool]$Uninstall, [string]$Ref, [string]$ScriptFolder)
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'
    $name = 'ultimate-ui-ux'
    $base = if ($Project) { (Get-Location).ProviderPath } elseif ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }
    if (-not $Claude -and -not $Agents) { $Claude = $true; $Agents = $true }
    $targets = @()
    if ($Claude) { $targets += [IO.Path]::Combine($base, '.claude', 'skills', $name) }
    if ($Agents) { $targets += [IO.Path]::Combine($base, '.agents', 'skills', $name) }

    $temp = $null
    try {
        $source = $null
        if ($ScriptFolder) {
            $local = [IO.Path]::Combine($ScriptFolder, 'skills', $name)
            if (Test-Path -LiteralPath (Join-Path $local 'SKILL.md')) { $source = $local }
        }
        if (-not $source -and -not $Uninstall) {
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            $temp = Join-Path ([IO.Path]::GetTempPath()) ('uiux-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
            New-Item -ItemType Directory -Path $temp | Out-Null
            Write-Host 'Downloading AdityaOops/Ultimate-UI-UX ...'
            $zip = Join-Path $temp 's.zip'
            for ($try = 1; $true; $try++) {
                try {
                    Invoke-WebRequest -UseBasicParsing -Uri "https://codeload.github.com/AdityaOops/Ultimate-UI-UX/zip/$Ref" -OutFile $zip
                    break
                }
                catch { if ($try -ge 4) { throw }; Start-Sleep -Seconds (2 * $try) }
            }
            Add-Type -AssemblyName System.IO.Compression.FileSystem
            [IO.Compression.ZipFile]::ExtractToDirectory($zip, (Join-Path $temp 'x'))
            $root = Get-ChildItem -LiteralPath (Join-Path $temp 'x') -Directory | Select-Object -First 1
            $source = [IO.Path]::Combine($root.FullName, 'skills', $name)
            if (-not (Test-Path -LiteralPath (Join-Path $source 'SKILL.md'))) { throw 'The download did not contain the skill.' }
        }

        $skipped = @()
        foreach ($dir in $targets) {
            if (Test-Path -LiteralPath $dir) {
                # Only ever replace or remove a folder that is this skill.
                $file = Join-Path $dir 'SKILL.md'
                $ours = (Test-Path -LiteralPath $file) -and [bool](Select-String -LiteralPath $file -Pattern "^name: $name\s*$" -Quiet)
                if (-not $ours) { $skipped += $dir; continue }
            }
            if ($Uninstall) {
                if (Test-Path -LiteralPath $dir) { Remove-Item -LiteralPath $dir -Recurse -Force; Write-Host "Removed $dir" }
                else { Write-Host "Not installed at $dir" }
                continue
            }
            $new = "$dir.new"
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dir) | Out-Null
            if (Test-Path -LiteralPath $new) { Remove-Item -LiteralPath $new -Recurse -Force }
            Copy-Item -LiteralPath $source -Destination $new -Recurse
            if (Test-Path -LiteralPath $dir) { Remove-Item -LiteralPath $dir -Recurse -Force }
            Move-Item -LiteralPath $new -Destination $dir
            $label = if ($dir -like '*.claude*') { 'Claude Code' } else { 'Codex, Antigravity, Cursor and others' }
            Write-Host "Installed for ${label}: $dir"
        }
        if ($skipped) { throw "Something else is already at $($skipped -join ', '). Move it and run this again." }
        if (-not $Uninstall) {
            Write-Host ''
            Write-Host 'Start a new session and ask: "Use ultimate-ui-ux to design a landing page for ..."'
        }
    }
    finally {
        if ($temp -and (Test-Path -LiteralPath $temp)) { Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue }
    }
}

Install-UltimateUiUx -Project $Project -Claude $Claude -Agents $Agents -Uninstall $Uninstall -Ref $Ref -ScriptFolder $PSScriptRoot
