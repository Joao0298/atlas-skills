$ErrorActionPreference = "Stop"
$Image = "atlas/skill-comply:2.1.358"
$Workspace = Join-Path (Get-Location).Path "docker\skill-comply\.fixture-workspace"
if (Test-Path $Workspace) { Remove-Item -LiteralPath $Workspace -Recurse -Force }
New-Item -ItemType Directory -Path $Workspace | Out-Null
try {
    docker image inspect $Image *> $null
    if ($LASTEXITCODE -ne 0) { throw "Image not found. Build it first using the README command." }

    $Common = @("--rm", "--pull=never", "--platform", "linux/amd64", "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,noexec,nosuid,size=128m", "--cap-drop=ALL", "--security-opt=no-new-privileges", "--pids-limit=128", "--memory=1g", "--cpus=1", "--user=10001:10001", "--workdir", "/workspace", "--env", "HOME=/tmp")
    $uid = & docker run @Common $Image id -u
    if ($LASTEXITCODE -ne 0 -or $uid.Trim() -ne "10001") { throw "Non-root UID validation failed: $uid" }

    $version = & docker run @Common $Image claude --version
    if ($LASTEXITCODE -ne 0 -or $version -notmatch "2\.1\.358") { throw "Claude CLI version validation failed: $version" }

    $yaml = & docker run @Common $Image python -c "import yaml; print(yaml.__version__)"
    if ($LASTEXITCODE -ne 0 -or $yaml.Trim() -ne "6.0.3") { throw "PyYAML validation failed: $yaml" }

    & docker run @Common --mount "type=bind,source=$Workspace,target=/workspace" $Image touch /workspace/.atlas-fixture
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path (Join-Path $Workspace ".atlas-fixture"))) { throw "Writable workspace mount validation failed." }

    & docker run @Common $Image touch /tmp/.atlas-fixture
    if ($LASTEXITCODE -ne 0) { throw "Writable tmpfs validation failed." }

    $RootArgs = @("--rm", "--pull=never", "--platform", "linux/amd64", "--network", "none", "--read-only", "--user=0:0")
    try { & docker run @RootArgs $Image touch /usr/local/.atlas-rootfs-write-test 2>$null } catch { }
    if ($LASTEXITCODE -eq 0) { throw "Read-only root filesystem validation failed." }

    $global:LASTEXITCODE = 0
    Write-Output "PASS: non-root UID, pinned Claude CLI, PyYAML, writable workspace, writable tmpfs, read-only root, no network."
}
finally {
    if (Test-Path $Workspace) { Remove-Item -LiteralPath $Workspace -Recurse -Force }
}
