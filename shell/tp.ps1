# Dot-source this file from your PowerShell profile.
function tp {
  if ($args.Count -eq 0) { python -m tp.cli --help; return }
  $first = [string]$args[0]
  $management = @('--help','-h','--list','-l','--names','-n','--add','--delete','--version')
  $env:TP_CWD = (Get-Location).Path
  try {
    if ($management -contains $first -or $first.StartsWith('-')) {
      python -m tp.cli @args
    } else {
      $target = ($args | ForEach-Object { [string]$_ }) -join ' '
      $dest = python -m tp.cli --resolve $target
      if ($LASTEXITCODE -eq 0) { Set-Location -LiteralPath ($dest | Select-Object -Last 1) }
    }
  } finally { Remove-Item Env:TP_CWD -ErrorAction SilentlyContinue }
}
