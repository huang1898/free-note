param(
    [string]$ComponentRoot,
    [string]$UnpackTo,
    [switch]$PackageOnly
)
# Build the editor first. Packaging always starts from source assets, never a used profile.
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    if (!$PackageOnly) {
        $vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
        $msbuild = & $vswhere -latest -products '*' -version '[17.5,18)' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -find 'MSBuild\Current\Bin\amd64\MSBuild.exe' | Select-Object -First 1
        if (!$msbuild) { throw 'Visual Studio 2022 17.5+ with C++ v143 and the Windows SDK is required.' }
        $oldCL = $env:CL
        try {
            $env:CL = "$oldCL /MP6"
            & $msbuild PowerEditor\visual.net\notepadPlus.sln /m:2 /p:Configuration=Release /p:Platform=x64 /nologo /v:minimal
            if ($LASTEXITCODE -ne 0) { throw "MSBuild failed ($LASTEXITCODE)" }
        } finally { $env:CL = $oldCL }
    }
    $options = @()
    if (!$ComponentRoot -and (Test-Path -LiteralPath 'bin\plugins\Config\nppPluginList.dll')) {
        $ComponentRoot = 'bin'
    }
    if ($ComponentRoot) { $options += @('--components', $ComponentRoot) }
    if ($UnpackTo) { $options += @('--unpack', $UnpackTo) }
    & python free-note\package.py @options
    if ($LASTEXITCODE -ne 0) { throw 'Packaging failed' }
} finally { Pop-Location }
