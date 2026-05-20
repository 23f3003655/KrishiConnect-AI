Set-Location -LiteralPath $PSScriptRoot\frontend
npm.cmd run dev -- --host 127.0.0.1 *>&1 | Tee-Object -FilePath vite.wrapper.log
